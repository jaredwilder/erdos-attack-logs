"""
EG203 R40 — Bonferroni-like tightening via FORCED-OVERLAP pairs.

For a pair of candidate primes (p, q) at modulus M with lcms L_p, L_q:
  - If gcd(L_p, L_q) == 1: CRT lifts (Z/L_p) x (Z/L_q) bijectively to Z/(L_p*L_q),
    and EVERY coset choice (c_p, c_q) produces a unique compatible residue in
    <2,3>_{pq}. Therefore |C_p ∩ C_q| = M^2 / (L_p * L_q) is FORCED non-zero
    regardless of coset choices.
  - If gcd(L_p, L_q) > 1: intersection MAY be zero for some assignments.

For the FORCED-non-zero pairs, the inclusion-exclusion correction is GUARANTEED:
    |covered| <= M^2 * S(M) - M^2 * T_forced(M)
where T_forced(M) = sum_{(p,q), gcd(L_p,L_q)=1} 1/(L_p * L_q).

Tighter bound: X*(M) >= (M-1)^2 - M^2 (S(M) - T_forced(M)).

Compute T_forced for all exception M (from R39) and check which become PROVEN.
"""

import sys, time, json
from sympy import n_order, primerange
from math import lcm, gcd
import numpy as np

sys.stdout.reconfigure(line_buffering=True)

# Exception M values from R39
EXCEPTION_M = [
    5040, 7920, 10080, 15120, 15840, 18480, 20160, 23760, 25200, 27720,
    30240, 31680, 35280, 36960, 39600, 40320, 41580, 45360, 46800, 47520,
    50400, 51480, 55440, 60480, 63360, 65520, 69300, 70560, 71280, 73920,
    75600, 79200, 80640, 83160, 85680, 87120, 90720, 92400, 93600, 95040,
    95760, 97020, 98280
]
PMAX = 500000

def candidates_at_M(M, primes_pool):
    return [(p, d2, d3, L) for (p, d2, d3, L) in primes_pool if M % d2 == 0 and M % d3 == 0]

def main():
    t0 = time.time()
    print(f">> R40: forced-overlap tightening at {len(EXCEPTION_M)} exception M", flush=True)

    print(">> Building universal prime pool...", flush=True)
    primes_pool = []
    for p in primerange(5, PMAX + 1):
        try:
            d2 = n_order(2, p); d3 = n_order(3, p)
        except Exception:
            continue
        L = lcm(d2, d3)
        if L > max(EXCEPTION_M):
            continue
        primes_pool.append((p, d2, d3, L))
    print(f"   Pool size: {len(primes_pool)}", flush=True)

    print(">> Per-M analysis:", flush=True)
    print(f"{'M':>7} {'|cand|':>7} {'S(M)':>8} {'T_forc':>10} {'S-T_f':>8} {'bound':>8} {'NEG?':>10} {'X_LB_tight':>13}", flush=True)

    results = []
    for M in EXCEPTION_M:
        cands = candidates_at_M(M, primes_pool)
        n = len(cands)
        S = sum(1.0 / c[3] for c in cands)
        # Forced overlap pairs: gcd(L_p, L_q) == 1
        T_forced = 0.0
        forced_pairs = 0
        for i in range(n):
            for j in range(i+1, n):
                Li = cands[i][3]; Lj = cands[j][3]
                if gcd(Li, Lj) == 1:
                    T_forced += 1.0 / (Li * Lj)
                    forced_pairs += 1
        bound = 1.0 - 2.0 / M
        S_tight = S - T_forced
        proven = S_tight <= bound
        X_LB_tight = (M-1)**2 - M**2 * S_tight
        marker = "PROVEN" if proven else "open"
        print(f"{M:>7d} {n:>7d} {S:>8.4f} {T_forced:>10.4f} {S_tight:>8.4f} {bound:>8.4f} {marker:>10} {X_LB_tight:>13.1f}", flush=True)
        results.append({"M": M, "n_cand": n, "S": S, "T_forced": T_forced, "S_minus_T": S_tight,
                        "bound": bound, "proven_neg": proven, "X_LB_tight": X_LB_tight,
                        "forced_pairs": forced_pairs})

    n_newly_proven = sum(1 for r in results if r["proven_neg"])
    print(flush=True)
    print(f"================ R40 RESULT ================", flush=True)
    print(f"Of {len(EXCEPTION_M)} exception M, forced-overlap tightening proves: {n_newly_proven}", flush=True)
    if n_newly_proven > 0:
        proven_Ms = [r["M"] for r in results if r["proven_neg"]]
        print(f"Newly proven negative: {proven_Ms}", flush=True)
    still_open = [r["M"] for r in results if not r["proven_neg"]]
    print(f"Still open (density+forced bound insufficient): {still_open}", flush=True)
    print(f"Elapsed: {time.time()-t0:.1f}s", flush=True)

    out = {"exception_M": EXCEPTION_M, "results": results,
           "n_newly_proven": n_newly_proven,
           "still_open": still_open}
    with open("step3_r40_result.json", "w") as f:
        json.dump(out, f, indent=2)

if __name__ == "__main__":
    main()
