"""
EG203 R22 — EXHAUSTIVE max-cover at small M to compute EXACT C*(M).

At M=12: 3 candidates {5, 7, 13}, ~288 coset combos. Enumerate ALL.
At M=24, 36, 60: enumerate where tractable (under 100M combos).

For each: compute EXACT C* by brute force, compare to greedy.
Trajectory of C*(M) tells us how the EXACT optimum scales (vs greedy bound).
"""

import sys
import time
import json
import numpy as np
from sympy import n_order, primerange
from math import gcd, lcm
from itertools import product as iproduct

sys.stdout.reconfigure(line_buffering=True)

PMAX = 200_000

def enumerate_candidates(M, Pmax):
    out = []
    for p in primerange(5, Pmax + 1):
        if pow(2, M, p) != 1 or pow(3, M, p) != 1:
            continue
        d2 = n_order(2, p)
        d3 = n_order(3, p)
        out.append((p, d2, d3))
    return out

def base_coset_labels(p, d2, d3):
    powers2 = np.array([pow(2, k, p) for k in range(d2)], dtype=np.int64)
    powers3 = np.array([pow(3, l, p) for l in range(d3)], dtype=np.int64)
    return (powers2[:, None] * powers3[None, :]) % p

def coset_mask(p, d2, d3, c, L):
    labels = base_coset_labels(p, d2, d3)
    block = (labels == c)
    k_mod = np.arange(L) % d2
    l_mod = np.arange(L) % d3
    return block[k_mod[:, None], l_mod[None, :]]

def exhaustive_max_cover(M, candidates):
    """Enumerate all coset combinations, return max coverage."""
    L = M
    # Compute interior mask
    interior = np.ones((L, L), dtype=bool)
    interior[0, :] = False
    interior[:, 0] = False
    interior_n = int(interior.sum())

    # For each prime, list of cosets and their masks (restricted to interior)
    prime_masks = []
    for (p, d2, d3) in candidates:
        labels = base_coset_labels(p, d2, d3)
        unique_c = sorted(set(int(v) for v in labels.ravel()))
        masks_for_p = []
        for c in unique_c:
            m = coset_mask(p, d2, d3, c, L) & interior
            masks_for_p.append((c, m))
        prime_masks.append((p, masks_for_p))

    # Total combinations
    total_combos = 1
    for (_, masks) in prime_masks:
        total_combos *= len(masks)
    print(f"   total combinations: {total_combos:,}", flush=True)
    if total_combos > 5_000_000:
        print(f"   TOO MANY combinations; bailing out", flush=True)
        return None, None

    best_count = 0
    best_combo = None
    n_done = 0
    t0 = time.time()
    for combo in iproduct(*[masks for (_, masks) in prime_masks]):
        n_done += 1
        # OR all masks together
        union = combo[0][1].copy()
        for entry in combo[1:]:
            union |= entry[1]
        count = int(union.sum())
        if count > best_count:
            best_count = count
            best_combo = [(prime_masks[i][0], combo[i][0]) for i in range(len(combo))]
            if n_done % 100000 == 0:
                print(f"   {n_done}/{total_combos} combos, best so far = {best_count} ({best_count/interior_n:.4f})", flush=True)
    return best_count / interior_n, best_combo

def main():
    t0 = time.time()
    print(">> EG203 R22: EXHAUSTIVE max-cover at small M", flush=True)
    rows = []
    for M in [12, 24, 36, 60, 72, 120]:
        cands = enumerate_candidates(M, PMAX)
        S = sum(1.0 / lcm(d2, d3) for (p, d2, d3) in cands)
        indep_pred = 1.0 - np.exp(-S)
        n_combos = 1
        for (p, d2, d3) in cands:
            n_cosets = len(set(int(v) for v in base_coset_labels(p, d2, d3).ravel()))
            n_combos *= n_cosets
        print(f"\n>> M = {M}, |primes| = {len(cands)}, S = {S:.4f}, indep_pred = {indep_pred:.4f}, "
              f"combinations = {n_combos:,}", flush=True)
        if n_combos > 5_000_000:
            print(f"   skipping (too many combinations)", flush=True)
            continue
        t1 = time.time()
        C_star, best_combo = exhaustive_max_cover(M, cands)
        elapsed = time.time() - t1
        if C_star is not None:
            print(f"   EXACT C*({M}) = {C_star:.6f}  ({elapsed:.1f}s)", flush=True)
            print(f"   best combo: {best_combo}", flush=True)
            rows.append({
                "M": M, "n_primes": len(cands), "S": S,
                "indep_pred": indep_pred,
                "n_combinations": n_combos,
                "C_star_exact": C_star,
                "best_combo": [(int(p), int(c)) for (p, c) in best_combo],
                "elapsed_sec": elapsed,
            })

    print()
    print("================ R22 SUMMARY ================", flush=True)
    print(f"{'M':>6} {'|primes|':>10} {'S(M)':>8} {'indep_pred':>12} {'C*(M) exact':>14}", flush=True)
    for r in rows:
        print(f"{r['M']:>6} {r['n_primes']:>10} {r['S']:>8.4f} {r['indep_pred']:>12.4f} "
              f"{r['C_star_exact']:>14.6f}", flush=True)

    out = {"rows": rows, "elapsed_sec": time.time() - t0}
    with open("step3_r22_result.json", "w") as f:
        json.dump(out, f, indent=2)
    print(f">> Saved (total {time.time()-t0:.1f}s)", flush=True)

if __name__ == "__main__":
    main()
