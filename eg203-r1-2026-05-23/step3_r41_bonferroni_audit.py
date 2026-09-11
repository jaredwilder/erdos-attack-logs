"""
EG203 R41 — RIGOROUS deg-3 Bonferroni audit + R40 retraction check.

Bonferroni inequality (rigorous):
  deg 1 (UB):  |cov| <= sum_1
  deg 2 (LB):  |cov| >= sum_1 - sum_2
  deg 3 (UB):  |cov| <= sum_1 - sum_2 + sum_3
  deg 4 (LB):  |cov| >= sum_1 - sum_2 + sum_3 - sum_4

For UPPER bound on |cov| valid across ALL coset assignments:
  max_a |cov| <= sum_1 + max_a [sum_3^a - sum_2^a]
            <= sum_1 + max_a sum_3^a - min_a sum_2^a
            <= sum_1 + M^2 * U_3_max - M^2 * T_forced_pair
where:
  T_forced_pair = sum 1/(L_p L_q) over pairs with gcd(L_p, L_q) = 1
  U_3_max = sum 1/L_pqr over all triples (max possible triple intersection sum)

For rigorous negative: max_a |cov| < (M-1)^2.
  Need:  S + U_3_max - T_forced_pair < 1 - 2/M.

Compute these for each exception M and report honestly.

ALSO: R40 RETRACTION — its bound was |cov| <= M^2(S - T_forced), which is NOT
rigorous (ignores +sum_3 correction in Bonferroni deg-3 UB). This script computes
the proper rigorous version.
"""

import sys, time, json
from sympy import n_order, primerange
from math import lcm, gcd
import numpy as np

sys.stdout.reconfigure(line_buffering=True)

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
    print(f">> R41: RIGOROUS deg-3 Bonferroni audit at {len(EXCEPTION_M)} exception M", flush=True)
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
    print(f"   Pool: {len(primes_pool)}", flush=True)

    print(">> Per-M analysis:", flush=True)
    print(f"{'M':>7} {'n':>4} {'S':>7} {'T_fp':>7} {'U_3':>7} {'tot':>9} {'bd_thr':>7} {'PROVEN?':>10}", flush=True)
    results = []
    for M in EXCEPTION_M:
        cands = candidates_at_M(M, primes_pool)
        n = len(cands)
        L_arr = [c[3] for c in cands]
        S = sum(1.0 / L for L in L_arr)
        # T_forced_pair: pairs with gcd(L_p, L_q) = 1
        T_forced_pair = 0.0
        for i in range(n):
            for j in range(i+1, n):
                if gcd(L_arr[i], L_arr[j]) == 1:
                    T_forced_pair += 1.0 / (L_arr[i] * L_arr[j])
        # U_3_max: sum 1/L_pqr over all triples (max possible triple intersection sum)
        U_3_max = 0.0
        for i in range(n):
            for j in range(i+1, n):
                Lij = lcm(L_arr[i], L_arr[j])
                for k in range(j+1, n):
                    L_pqr = lcm(Lij, L_arr[k])
                    U_3_max += 1.0 / L_pqr
        bonferroni_total = S + U_3_max - T_forced_pair
        bound_threshold = 1.0 - 2.0/M
        proven = bonferroni_total < bound_threshold
        marker = "PROVEN" if proven else "open"
        print(f"{M:>7d} {n:>4d} {S:>7.4f} {T_forced_pair:>7.4f} {U_3_max:>7.4f} "
              f"{bonferroni_total:>9.4f} {bound_threshold:>7.4f} {marker:>10}", flush=True)
        results.append({"M": M, "n": n, "S": S, "T_forced_pair": T_forced_pair,
                        "U_3_max": U_3_max, "bonferroni_total": bonferroni_total,
                        "bound_threshold": bound_threshold, "proven": proven})

    n_proven = sum(1 for r in results if r["proven"])
    print(flush=True)
    print(f"================ R41 RIGOROUS RESULT ================", flush=True)
    print(f"Of {len(EXCEPTION_M)} exception M values, RIGOROUS deg-3 Bonferroni proves: {n_proven}", flush=True)
    if n_proven > 0:
        proven_Ms = [r["M"] for r in results if r["proven"]]
        print(f"Newly proven: {proven_Ms}", flush=True)
    still_open = [r["M"] for r in results if not r["proven"]]
    print(f"Still open: {len(still_open)} M values: {still_open}", flush=True)
    print(flush=True)
    print(">> R40 status: HEURISTIC, not fully rigorous (relied on subtraction of forced pair", flush=True)
    print("   intersections without including the deg-3 +sum_3 correction in Bonferroni UB).", flush=True)
    print("   R41 supersedes R40 with rigorous deg-3 UB. Above result is the truthful outcome.", flush=True)
    print(f"Elapsed: {time.time()-t0:.1f}s", flush=True)

    out = {"results": results, "n_proven": n_proven,
           "still_open": still_open}
    with open("step3_r41_bonferroni_audit.json", "w") as f:
        json.dump(out, f, indent=2)

if __name__ == "__main__":
    main()
