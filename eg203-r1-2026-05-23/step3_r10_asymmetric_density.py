"""
EG203 R10 — asymmetric LCM density.

For fixed L2 (small) and varying L3 (large), compute
  S(L2, L3) = sum_{p != 2,3, ord_p(2) | L2, ord_p(3) | L3} 1 / lcm(ord_p(2), ord_p(3))

Hypothesis: asymmetric L3 >> L2 brings in more candidate primes (wider 3-axis filter)
while keeping per-prime cell size small.
"""

import sys
import time
import json
from sympy import isprime, n_order, primerange
from math import gcd, lcm
import numpy as np

sys.stdout.reconfigure(line_buffering=True)

def compute_S_asymmetric(L2, L3, Pmax):
    S = 0.0
    n = 0
    cands = []
    for p in primerange(5, Pmax + 1):
        if pow(2, L2, p) != 1:
            continue
        if pow(3, L3, p) != 1:
            continue
        d2 = n_order(2, p)
        d3 = n_order(3, p)
        L = lcm(d2, d3)
        S += 1.0 / L
        cands.append({"p": p, "d2": d2, "d3": d3, "lcm": L})
        n += 1
    return S, n, cands

def main():
    t0 = time.time()
    Pmax = 200_000

    print(">> EG203 R10: asymmetric LCM density scaling", flush=True)
    print()

    # Pattern A: fix L2=5040, vary L3
    L2_fixed = 5040
    L3_seq = [5040, 25200, 360360, 720720, 12252240, 232792560]
    print(f">> Pattern A: L2 = {L2_fixed} (fixed); L3 varies", flush=True)
    print(f"{'L3':>12} {'|cand|':>8} {'S(L2,L3)':>12} {'log(L2*L3)':>12}", flush=True)
    A_rows = []
    for L3 in L3_seq:
        t1 = time.time()
        S, n, cands = compute_S_asymmetric(L2_fixed, L3, Pmax)
        elapsed = time.time() - t1
        print(f"{L3:>12,} {n:>8d} {S:>12.6f} {np.log(L2_fixed * L3):>12.4f}  ({elapsed:.1f}s)", flush=True)
        A_rows.append({"L2": L2_fixed, "L3": L3, "S": S, "n_candidates": n,
                       "logLL": float(np.log(L2_fixed * L3))})

    # Pattern B: vary L2 with L3 = 360360 fixed (mirror test)
    print()
    L3_fixed = 360360
    L2_seq = [144, 720, 2520, 5040, 25200]
    print(f">> Pattern B: L3 = {L3_fixed} (fixed); L2 varies", flush=True)
    print(f"{'L2':>12} {'|cand|':>8} {'S(L2,L3)':>12}", flush=True)
    B_rows = []
    for L2 in L2_seq:
        S, n, cands = compute_S_asymmetric(L2, L3_fixed, Pmax)
        print(f"{L2:>12,} {n:>8d} {S:>12.6f}", flush=True)
        B_rows.append({"L2": L2, "L3": L3_fixed, "S": S, "n_candidates": n})

    # Pattern C: symmetric M = M
    print()
    print(">> Pattern C: symmetric L2=L3=M (reference)", flush=True)
    M_seq = [144, 720, 2520, 5040, 25200, 360360, 720720]
    print(f"{'M':>12} {'|cand|':>8} {'S(M,M)':>12}", flush=True)
    C_rows = []
    for M in M_seq:
        S, n, cands = compute_S_asymmetric(M, M, Pmax)
        print(f"{M:>12,} {n:>8d} {S:>12.6f}", flush=True)
        C_rows.append({"L2": M, "L3": M, "S": S, "n_candidates": n})

    # Analysis: does asymmetric pattern A grow faster than symmetric C?
    print()
    print("================ R10 SUMMARY ================", flush=True)
    print(f"Pattern A (L2={L2_fixed}, L3 varying):", flush=True)
    s_at_L3_5040 = next(r["S"] for r in A_rows if r["L3"] == 5040)
    for r in A_rows:
        ratio = r["S"] / s_at_L3_5040
        print(f"  L3={r['L3']:>12,}: S={r['S']:.4f}  ratio_vs_baseline={ratio:.4f}", flush=True)

    print()
    print(f"Pattern C (symmetric L2=L3=M):", flush=True)
    s_at_M_5040 = next(r["S"] for r in C_rows if r["L2"] == 5040)
    for r in C_rows:
        ratio = r["S"] / s_at_M_5040
        print(f"  M={r['L2']:>12,}: S={r['S']:.4f}  ratio_vs_baseline={ratio:.4f}", flush=True)

    # Compare scaling: at fixed L2=5040, does increasing L3 give more density per torus log?
    print()
    print("Cross-pattern asymmetry test:", flush=True)
    print(f"  Sym at M=25200    (torus area 6.35e8, S=1.066)", flush=True)
    print(f"  Asym L2=5040, L3=720720 (torus area 3.63e9, S=...)", flush=True)
    print(f"  Asym L2=5040, L3=12252240 (torus area 6.18e10, S=...)", flush=True)

    out = {"A": A_rows, "B": B_rows, "C": C_rows, "Pmax": Pmax, "elapsed_sec": time.time() - t0}
    with open("step3_r10_result.json", "w") as f:
        json.dump(out, f, indent=2)
    print(f">> Saved (total {time.time()-t0:.1f}s)", flush=True)

if __name__ == "__main__":
    main()
