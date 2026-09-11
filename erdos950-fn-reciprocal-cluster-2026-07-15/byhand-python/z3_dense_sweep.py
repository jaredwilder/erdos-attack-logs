"""
Dense W-sweep per k, using the validated Z3 optimizer (fixed-endpoint formulation).
The sparse 5-sample sweep showed real non-monotonicity (forcing the top element to
sit exactly at W interacts with admissibility residues) -- sweeping over MANY W values
and taking the running max per k is equivalent to the more general "free top" question,
without needing a harder nonlinear model: max over W of (best admissible k-subset ending
exactly at W) = true best achievable S(k) up to that W ceiling.
"""
import z3, json, math

def primes_upto(n):
    if n < 2: return []
    sieve = [True]*(n+1); sieve[0]=sieve[1]=False
    for i in range(2,int(n**0.5)+1):
        if sieve[i]:
            for j in range(i*i, n+1, i): sieve[j]=False
    return [i for i in range(2,n+1) if sieve[i]]

def max_S_at_W(k, W, time_limit_ms=8000):
    relevant_primes = [p for p in primes_upto(k) if p >= 3]
    positions = list(range(2, W, 2))
    opt = z3.Optimize()
    opt.set("timeout", time_limit_ms)
    x = {p_: z3.Bool(f"x_{p_}") for p_ in positions}
    opt.add(z3.PbEq([(x[p_], 1) for p_ in positions], k - 2))
    for p in relevant_primes:
        avoid = {r: z3.Bool(f"avoid_{p}_{r}") for r in range(p)}
        opt.add(z3.PbEq([(avoid[r], 1) for r in range(p)], 1))
        for r in range(p):
            if 0 % p == r: opt.add(z3.Not(avoid[r]))
            if W % p == r: opt.add(z3.Not(avoid[r]))
        for pos in positions:
            r = pos % p
            opt.add(z3.Implies(x[pos], z3.Not(avoid[r])))
    terms = [z3.If(x[pos], z3.Q(1, W - pos), z3.RealVal(0)) for pos in positions]
    opt.maximize(z3.Sum(terms))
    if opt.check() == z3.unsat:
        return None
    model = opt.model()
    chosen = sorted([pos for pos in positions if z3.is_true(model.eval(x[pos], model_completion=True))])
    tup = [0] + chosen + [W]
    gaps = [W - b for b in tup[:-1]]
    S = sum(1.0 / g for g in gaps)
    return {"W": W, "S": S, "pattern": tup}

A008407 = [0,2,6,8,12,16,20,26,30,32,36,42,48,50,56,60,66,70,76,80,84,90,94,100,
           110,114,120,126,130,136,140,146,152,156,158,162,168,176,182,186,188,
           196,200,210,212,216,226,236,240,246,252,254,264,270,272,278]

def main():
    targets = [6, 8, 10, 12, 14, 16, 18, 20]
    summary = {}
    for k in targets:
        Dmin = A008407[k-1]
        Wmax = Dmin * 3
        Ws = list(range(Dmin, Wmax + 1, 2))
        best = None
        best_W = None
        for W in Ws:
            r = max_S_at_W(k, W)
            if r is None:
                continue
            if best is None or r["S"] > best["S"]:
                best = r
                best_W = W
        summary[k] = {"Dmin": Dmin, "Wmax_swept": Wmax, "n_W_tried": len(Ws),
                      "best_S": best["S"] if best else None,
                      "best_W": best_W, "best_pattern": best["pattern"] if best else None}
        print(f"k={k:2d}  Dmin={Dmin:4d}  swept W in [{Dmin},{Wmax}] step2 ({len(Ws)} values)  "
              f"BEST S={summary[k]['best_S']:.4f} at W={best_W}", flush=True)

    print("\n--- final trend: best-known S(k) vs k, and S(k)/log(k) ---")
    for k in targets:
        s = summary[k]["best_S"]
        print(f"k={k:2d}  best_S={s:.4f}  best_S/log(k)={s/math.log(k):.4f}")

    with open("z3_dense_sweep_results.json", "w") as fh:
        json.dump(summary, fh, indent=2)

if __name__ == "__main__":
    main()
