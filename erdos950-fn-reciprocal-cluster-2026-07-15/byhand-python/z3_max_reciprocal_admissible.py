"""
Real constrained optimization via Z3 (Microsoft Research SMT/OMT solver, pip: z3-solver).

Question: fixing window width W and tuple size k, what is the PROVABLY MAXIMAL
sum_{i} 1/(W - b_i) achievable by an admissible k-element subset of {0,2,4,...,W}
with 0 and W forced (endpoints)? This is a genuinely different optimization target
than "minimal diameter" (OEIS A008407) -- the backtracking search from the previous
pass found *a* valid pattern at the OEIS-minimal diameter, not the reciprocal-sum
maximizer at that diameter, and definitely not the maximizer over larger windows.

Z3's Optimize() with a real-valued linear objective (each term's coefficient
1/(W-p_i) is a FIXED rational once W is fixed, so the objective is linear in the
boolean choice variables -- no nonlinear arithmetic needed) gives a certified
optimum, not a heuristic.
"""
import z3
import json
from fractions import Fraction

def primes_upto(n):
    if n < 2: return []
    sieve = [True]*(n+1); sieve[0]=sieve[1]=False
    for i in range(2,int(n**0.5)+1):
        if sieve[i]:
            for j in range(i*i, n+1, i): sieve[j]=False
    return [i for i in range(2,n+1) if sieve[i]]

def max_reciprocal_sum_admissible(k, W, time_limit_ms=30000):
    """Exact optimum (or best bound found within time_limit) via Z3 Optimize()."""
    relevant_primes = [p for p in primes_upto(k) if p >= 3]
    positions = list(range(2, W, 2))  # interior even candidates

    opt = z3.Optimize()
    opt.set("timeout", time_limit_ms)

    x = {p_: z3.Bool(f"x_{p_}") for p_ in positions}

    # exactly (k-2) interior points chosen
    opt.add(z3.PbEq([(x[p_], 1) for p_ in positions], k - 2))

    # admissibility: for each prime p, exactly one residue is designated "avoided",
    # and NOTHING chosen (including forced endpoints 0, W) may land on it.
    for p in relevant_primes:
        avoid = {r: z3.Bool(f"avoid_{p}_{r}") for r in range(p)}
        opt.add(z3.PbEq([(avoid[r], 1) for r in range(p)], 1))
        # endpoints 0 and W must not sit on the avoided residue
        for r in range(p):
            if 0 % p == r:
                opt.add(z3.Not(avoid[r]))
            if W % p == r:
                opt.add(z3.Not(avoid[r]))
        # any chosen interior point must not sit on the avoided residue either
        for pos in positions:
            r = pos % p
            opt.add(z3.Implies(x[pos], z3.Not(avoid[r])))

    # objective: maximize sum of 1/(W - pos) over chosen interior points
    # (rational, exact -- Z3 handles Fraction-valued reals natively)
    terms = [z3.If(x[pos], z3.Q(1, W - pos), z3.RealVal(0)) for pos in positions]
    total = z3.Sum(terms)
    h = opt.maximize(total)

    result = opt.check()
    if result == z3.unsat:
        return {"k": k, "W": W, "status": "unsat", "note": "no admissible k-tuple fits in this window"}

    model = opt.model()
    chosen = sorted([pos for pos in positions if z3.is_true(model.eval(x[pos], model_completion=True))])
    tup = [0] + chosen + [W]
    gaps = [W - b for b in tup[:-1]]
    exact_S = sum(Fraction(1, g) for g in gaps)
    status = str(opt.upper(h))  # Z3's certified bound string (exact if optimal, else best bound)
    return {
        "k": k, "W": W, "status": "sat",
        "z3_reported_optimum": str(opt.upper(h)),
        "pattern": tup,
        "gaps_from_top": gaps,
        "exact_reciprocal_sum": str(exact_S),
        "reciprocal_sum_float": float(exact_S),
    }

def main():
    # (a) sanity cross-check: at the OEIS-minimal diameter, Z3's true max at that W
    #     must be >= what the earlier backtracking search found (it found *a* valid
    #     pattern there, not necessarily the reciprocal-sum maximizer)
    checks = [
        (8, 26, 0.5488),   # k=8: backtracking found S=0.5488 at minimal diameter W=26
        (10, 32, 1.0161),
        (14, 50, 1.0219),
        (20, 80, 1.1370),
    ]
    print("=== cross-check: Z3 optimum at OEIS-minimal diameter vs backtracking's S ===")
    out = []
    for k, W, prior_S in checks:
        r = max_reciprocal_sum_admissible(k, W)
        r["prior_backtracking_S"] = prior_S
        out.append(r)
        print(json.dumps(r, indent=2))

    print("\n=== does relaxing the window (same k, bigger W) buy a higher optimum? ===")
    sweep = []
    for k in [8, 12, 16]:
        for W in [None]:
            pass
    for k, Ws in [(8, [26, 40, 60, 90, 130]), (12, [42, 70, 110, 170]), (16, [60, 100, 160, 240])]:
        for W in Ws:
            r = max_reciprocal_sum_admissible(k, W)
            sweep.append(r)
            print(f"k={k:2d} W={W:4d}  status={r['status']}  S={r.get('reciprocal_sum_float')}")

    with open("z3_max_reciprocal_results.json", "w") as fh:
        json.dump({"cross_check": out, "window_sweep": sweep}, fh, indent=2)

if __name__ == "__main__":
    main()
