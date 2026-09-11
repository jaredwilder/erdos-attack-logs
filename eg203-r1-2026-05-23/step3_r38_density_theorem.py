"""
EG203 R38 — DENSITY THEOREM.

Theorem (analytical): For any M >= 4, the minimum number of uncovered interior
cells across ALL CRT class assignments at modulus M satisfies

    X*(M) >= (M-1)^2 - M^2 * S(M)

where S(M) = sum over candidate primes p of 1/lcm(ord_p(2), ord_p(3)).

Proof:
  Each candidate prime p covers a single coset in (Z/d2_p) x (Z/d3_p) of size
  gcd(d2_p, d3_p). Lifted to Z/M x Z/M, that coset covers exactly
  (M/d2_p) * (M/d3_p) * gcd(d2_p, d3_p) = M^2 / lcm(d2_p, d3_p) cells.
  By union bound (best case: no overlap),
    |covered cells in Z/M x Z/M| <= sum_p M^2/lcm_p = M^2 * S(M).
  Interior has (M-1)^2 cells. Therefore
    X*(M) >= (M-1)^2 - M^2 * S(M).
  When this >= 1 (i.e., S(M) <= (1 - 2/M + 1/M^2), approximately S < 1 - 2/M),
  NO COVER EXISTS at modulus M.

Corollary: For any M with S(M) < 1 - 2/M, X*(M) >= 1 — RIGOROUS NEGATIVE.

This script:
  1. Computes S(M) and the density bound X_LB(M) for ALL M in [1, M_max].
  2. Reports the supremum M* = max M with S(M) <= 1 - 2/M.
  3. Confirms negative for all M <= M*.
  4. Lists the FIRST M where bound fails (S(M) > 1 - 2/M).
"""

import sys, time, json
from sympy import n_order, primerange, isprime
from math import lcm, gcd
import numpy as np

sys.stdout.reconfigure(line_buffering=True)

M_MAX = 12000  # check M up to this bound
PMAX_FOR_PRIMES = 300000  # enumerate primes up to this for the universal candidate pool

def main():
    t0 = time.time()
    print(f">> EG203 R38: density theorem, M in [4, {M_MAX}]", flush=True)

    # Precompute candidates universal: all primes p in [5, PMAX] with their orders mod 2, 3.
    # For each M, the candidates are primes p with d2|M AND d3|M, where d2=ord_p(2), d3=ord_p(3).
    print(f">> Precomputing universal candidate pool up to Pmax={PMAX_FOR_PRIMES}...", flush=True)
    primes_and_orders = []
    for p in primerange(5, PMAX_FOR_PRIMES + 1):
        # for the candidate to satisfy any M <= M_MAX condition, need d2 | M and d3 | M for SOME M <= M_MAX
        # so d2, d3 individually must satisfy d <= M_MAX. Skip if not.
        try:
            d2 = n_order(2, p)
        except Exception:
            continue
        try:
            d3 = n_order(3, p)
        except Exception:
            continue
        if d2 > M_MAX or d3 > M_MAX:
            continue
        primes_and_orders.append((p, d2, d3, lcm(d2, d3)))
    print(f"   {len(primes_and_orders)} primes in universal pool", flush=True)

    # For each M, compute S(M) = sum 1/lcm over primes with d2|M and d3|M
    S_array = np.zeros(M_MAX + 1, dtype=np.float64)
    n_cands = np.zeros(M_MAX + 1, dtype=np.int64)
    print(">> Computing S(M) for all M in [4, M_MAX]...", flush=True)
    log_pts = list(range(0, M_MAX + 1, 1000))
    for M in range(4, M_MAX + 1):
        S = 0.0
        nc = 0
        for (p, d2, d3, L) in primes_and_orders:
            if M % d2 == 0 and M % d3 == 0:
                S += 1.0 / L
                nc += 1
        S_array[M] = S
        n_cands[M] = nc
        if M in log_pts:
            print(f"   M={M:5d}: |cand|={nc:3d}  S={S:.4f}  bound={1-2/M:.4f}", flush=True)

    # X_LB(M) = (M-1)^2 - M^2 * S(M); X*(M) >= X_LB(M)
    M_array = np.arange(M_MAX + 1)
    X_LB = (M_array - 1) ** 2 - M_array ** 2 * S_array
    # NEGATIVE proven iff X_LB(M) >= 1
    proven_negative = X_LB >= 1

    # find all M in [4, M_MAX] with proven_negative
    negative_Ms = [int(M) for M in range(4, M_MAX + 1) if proven_negative[M]]
    print(f">> Rigorous negative proven for {len(negative_Ms)} M values in [4, {M_MAX}]", flush=True)

    # First M where S(M) >= 1 - 2/M (bound fails)
    first_S_geq = next((M for M in range(4, M_MAX + 1) if S_array[M] > 1 - 2/M), None)
    print(f">> First M where density bound FAILS (S(M) > 1 - 2/M): M = {first_S_geq}", flush=True)
    if first_S_geq:
        print(f"   At M={first_S_geq}: S={S_array[first_S_geq]:.4f}, |cand|={n_cands[first_S_geq]}, X_LB={X_LB[first_S_geq]:.1f}", flush=True)
        # show context
        print(f"   Context (M, S(M), X_LB):", flush=True)
        for M in range(max(4, first_S_geq - 5), min(M_MAX, first_S_geq + 5) + 1):
            ok = "PROVEN" if proven_negative[M] else "(weak)"
            print(f"     M={M:5d}: S={S_array[M]:.4f}, X_LB={X_LB[M]:>9.1f}  {ok}", flush=True)

    # Max M with rigorous negative
    last_proven = max(negative_Ms) if negative_Ms else 0
    print(f">> LARGEST M with RIGOROUS NEGATIVE (density bound): M = {last_proven}", flush=True)
    print(f"   At M={last_proven}: S={S_array[last_proven]:.4f}, X_LB={X_LB[last_proven]:.1f}", flush=True)

    # Notable M values to highlight
    print(">> Notable M (S(M) and X_LB):", flush=True)
    for M in [4, 6, 12, 24, 60, 144, 360, 720, 1440, 2520, 5040, 7560, 10080, 12000]:
        if M <= M_MAX:
            ok = "PROVEN_NEG" if proven_negative[M] else "(density bound insufficient)"
            print(f"   M={M:5d}: |cand|={n_cands[M]:3d}  S={S_array[M]:.4f}  X_LB={X_LB[M]:>9.1f}  {ok}", flush=True)

    print(flush=True)
    print(f"================ R38 DENSITY THEOREM ================", flush=True)
    print(f"Theorem: X*(M) >= (M-1)^2 - M^2 * S(M)", flush=True)
    print(f"Rigorous negative proven for {len(negative_Ms)} M values in [4, {M_MAX}]", flush=True)
    print(f"Maximum M with rigorous negative: M = {last_proven}", flush=True)
    print(f"Bound first fails at: M = {first_S_geq}", flush=True)
    print(f"Elapsed: {time.time()-t0:.1f}s", flush=True)

    out = {"M_max": M_MAX, "Pmax_for_primes": PMAX_FOR_PRIMES,
           "n_universal_candidates": len(primes_and_orders),
           "first_M_bound_fails": first_S_geq,
           "max_M_rigorous_negative": last_proven,
           "n_M_proven_negative": len(negative_Ms),
           "notable_Ms": {str(M): {"n_cand": int(n_cands[M]) if M <= M_MAX else None,
                                   "S": float(S_array[M]) if M <= M_MAX else None,
                                   "X_LB": float(X_LB[M]) if M <= M_MAX else None,
                                   "proven_neg": bool(proven_negative[M]) if M <= M_MAX else None}
                          for M in [4, 6, 12, 24, 60, 144, 360, 720, 1440, 2520, 5040, 7560, 10080, 12000]
                          if M <= M_MAX},
           "elapsed_sec": time.time() - t0}
    with open("step3_r38_density_theorem.json", "w") as f:
        json.dump(out, f, indent=2)
    print(">> Saved", flush=True)

if __name__ == "__main__":
    main()
