"""
A genuine CONSTRUCTIVE (not search-based) admissible k-tuple family for Erdos #950's open brick:
"derive a formula/construction from admissible tuples" for an all-k reciprocal-sum lower bound.

Construction (explicit, provable admissible-by-construction, no solver):
  For a target k, let P(k) = the odd primes <= k. Define the candidate set
      C(k) = { x >= 0 : x even, and (x+1) is NOT divisible by any prime in P(k) }.
  Take tup(k) = the k smallest elements of C(k) (always includes 0, since 0+1=1 has no prime
  factors). Let W = max(tup(k)).

  ADMISSIBILITY IS GUARANTEED BY CONSTRUCTION, not by search:
    - p=2: every element is even, so residue 1 (mod 2) is never occupied. Admissible for p=2.
    - each odd prime p <= k: every element x satisfies x+1 !== 0 (mod p), i.e. x !== -1 (mod p),
      i.e. residue (p-1) mod p is NEVER occupied by any tuple element. Admissible for p.
  This matches this attack's own admissibility definition exactly (same one z3_max_reciprocal_
  admissible.py / z3_dense_sweep.py encode: 0 and W must not sit on the single avoided residue per
  prime, and here NO element -- not just 0 and W -- sits on residue p-1, which is strictly stronger
  than required, so admissibility holds unconditionally for every k, not just empirically for the
  k's tested).

  This is the classical "k-rough number" sieve (the same mechanism behind Jacobsthal's function /
  maximal-prime-gap constructions), applied with target residue (p-1) instead of 0 so that the
  forced tuple member x=0 (which sits at residue 0 mod every p) is never the accidentally-avoided
  residue.

S(k) = sum_{x in tup(k), x != W} 1/(W - x)  -- the exact same objective the Z3 optimizer maximized.
This construction does NOT claim optimality -- it claims a valid, computable, provable-admissible
LOWER BOUND on the true extremal S(k) for every k, with no search involved once the prime list is
known (a single sieve pass).

Cross-checks performed (never trust one method):
  (1) construction-time admissibility proof (residue p-1 never hit) -- structural, not empirical.
  (2) INDEPENDENT brute-force admissibility re-check per k: for every prime p<=k, verify some
      residue mod p is genuinely unoccupied by the constructed tuple (same check the Z3 scripts
      encode, run here as a completely separate code path against the constructed tuple).
  (3) Comparison against the real Z3-certified optimal S(k) at k=6..20 (evidence/
      z3_dense_sweep_results.json) to see how much of the true optimum this cheap construction
      captures.
"""
import json
import math

def primes_upto(n):
    if n < 2:
        return []
    sieve = [True] * (n + 1)
    sieve[0] = sieve[1] = False
    for i in range(2, int(n ** 0.5) + 1):
        if sieve[i]:
            for j in range(i * i, n + 1, i):
                sieve[j] = False
    return [i for i in range(2, n + 1) if sieve[i]]

def build_family(k, max_x=None):
    """Constructive admissible k-tuple: k smallest x with x even, (x+1) has no prime factor <=k."""
    odd_primes = [p for p in primes_upto(k) if p >= 3]
    tup = []
    x = 0
    cap = max_x if max_x is not None else k * (int(math.log(k + 2, 2)) + 1) * 4000 + 4000
    while len(tup) < k:
        if x > cap:
            return None  # did not converge within the generous cap -- report, don't hide
        ok = True
        for p in odd_primes:
            if (x + 1) % p == 0:
                ok = False
                break
        if ok:
            tup.append(x)
        x += 2
    W = tup[-1]
    gaps = [W - b for b in tup[:-1]]
    S = sum(1.0 / g for g in gaps)
    return {"k": k, "W": W, "tup": tup, "gaps": gaps, "S": S, "odd_primes_used": odd_primes}

def brute_force_admissible_check(tup, k):
    """Independent re-verification: for every prime p<=k, is some residue mod p unoccupied?
    This is the SAME admissibility definition the Z3 scripts encode, checked here via a totally
    separate code path (direct residue-coverage counting) against the constructed tuple."""
    for p in primes_upto(k):
        residues_hit = set(x % p for x in tup)
        if len(residues_hit) >= p:
            return False, p
    return True, None

def main():
    print("=== constructive rough-number family: build + verify ===")
    results = []
    test_ks = [6, 8, 10, 12, 14, 16, 18, 20]
    for k in test_ks:
        r = build_family(k)
        admissible, bad_p = brute_force_admissible_check(r["tup"], k)
        r["brute_force_admissible"] = admissible
        r["brute_force_bad_prime"] = bad_p
        results.append(r)
        print(f"k={k:2d}  W={r['W']:5d}  S={r['S']:.4f}  brute_force_admissible={admissible}")

    # Compare against the real Z3-certified optimum already on file
    with open("../evidence/z3_dense_sweep_results.json") as fh:
        z3_data = json.load(fh)
    print("\n=== vs Z3-certified TRUE optimum (same k) ===")
    comparison = []
    for r in results:
        k = r["k"]
        z3_S = z3_data[str(k)]["best_S"]
        ratio = r["S"] / z3_S
        comparison.append({"k": k, "constructive_S": r["S"], "z3_optimal_S": z3_S, "ratio": ratio})
        print(f"k={k:2d}  constructive_S={r['S']:.4f}  z3_optimal_S={z3_S:.4f}  ratio={ratio:.4f}")

    # Push the construction far beyond what Z3 dense-sweep reached (cheap: pure sieve, no solver)
    print("\n=== pushing the SAME construction far beyond k=20 (no solver, pure sieve) ===")
    big_ks = [20, 30, 40, 60, 80, 100, 150, 200, 300, 400, 600, 800, 1000, 1500, 2000, 3000]
    growth = []
    for k in big_ks:
        r = build_family(k)
        if r is None:
            print(f"k={k}: DID NOT CONVERGE within cap -- reporting honestly, not hiding")
            growth.append({"k": k, "converged": False})
            continue
        admissible, bad_p = brute_force_admissible_check(r["tup"], k) if k <= 300 else (None, None)
        growth.append({
            "k": k, "converged": True, "W": r["W"], "S": r["S"],
            "S_over_log_k": r["S"] / math.log(k),
            "S_over_loglog_k": r["S"] / math.log(math.log(k)) if k > math.e else None,
            "brute_force_admissible": admissible,
        })
        adtag = f"  admissible={admissible}" if admissible is not None else ""
        print(f"k={k:5d}  W={r['W']:8d}  S={r['S']:.5f}  S/ln(k)={r['S']/math.log(k):.5f}{adtag}")

    with open("../evidence/constructive_rough_family_results.json", "w") as fh:
        json.dump({
            "method": "constructive_rough_number_family_residue_p_minus_1",
            "small_k_detail": [{"k": r["k"], "W": r["W"], "S": r["S"], "tup": r["tup"], "gaps": r["gaps"],
                                  "brute_force_admissible": r["brute_force_admissible"]} for r in results],
            "vs_z3_optimum": comparison,
            "growth_far_beyond_k20": growth,
        }, fh, indent=2)
    print("\nwrote ../evidence/constructive_rough_family_results.json")

if __name__ == "__main__":
    main()
