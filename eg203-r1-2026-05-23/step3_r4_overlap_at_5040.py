"""
EG203 R4 — overlap-adjusted coverage at L2=L3=5040 (density threshold).
Vectorized version: precompute lift indices ONCE per (prime, coset), evaluate
greedy hit counts via numpy uncovered[indices].sum().
"""

import sys
from sympy import isprime, n_order, primerange
from math import gcd, lcm
import numpy as np
import json
import time

# Unbuffered stdout
sys.stdout.reconfigure(line_buffering=True)

L2 = 5040
L3 = 5040
PMAX = 200000

def enumerate_candidates(L2, L3, Pmax):
    out = []
    for p in primerange(5, Pmax + 1):
        if p in (2, 3):
            continue
        if pow(2, L2, p) != 1:
            continue
        if pow(3, L3, p) != 1:
            continue
        d2 = n_order(2, p)
        d3 = n_order(3, p)
        out.append((p, d2, d3))
    return out

def compute_cosets(p, d2, d3):
    powers2 = [pow(2, k, p) for k in range(d2)]
    powers3 = [pow(3, l, p) for l in range(d3)]
    cosets = {}
    for k in range(d2):
        for l in range(d3):
            c = (powers2[k] * powers3[l]) % p
            cosets.setdefault(c, []).append((k, l))
    return cosets

def lift_coset_indices_vec(pairs, d2, d3, L2, L3):
    """Vectorized lift: flat indices of all (K, L) in Z/L2 x Z/L3 covered."""
    n_pairs = len(pairs)
    nK = L2 // d2  # K-block size per pair
    nL = L3 // d3
    out = np.empty(n_pairs * nK * nL, dtype=np.int64)
    for i, (k, l) in enumerate(pairs):
        Ks = np.arange(k, L2, d2)                 # shape (nK,)
        Ls = np.arange(l, L3, d3)                 # shape (nL,)
        idx = Ks[:, None] * L3 + Ls[None, :]      # shape (nK, nL)
        out[i*nK*nL : (i+1)*nK*nL] = idx.ravel()
    return out

def main():
    t0 = time.time()
    print(f">> EG203 R4 vectorized: L2=L3={L2}, Pmax={PMAX}", flush=True)
    print(">> Enumerating candidates...", flush=True)
    candidates = enumerate_candidates(L2, L3, PMAX)
    print(f"   |candidates| = {len(candidates)}", flush=True)

    density_sum = 0.0
    cand_info = []
    for (p, d2, d3) in candidates:
        l_ = lcm(d2, d3)
        density_sum += 1.0 / l_
        cand_info.append({"p": p, "d2": d2, "d3": d3, "lcm": l_})
    print(f"   S(M={L2}) = {density_sum:.6f} (necessary condition >= 1.0)", flush=True)

    interior_cells = (L2 - 1) * (L3 - 1)
    print(f">> Torus: {L2*L3:,}  Interior: {interior_cells:,}", flush=True)

    # bitset
    uncovered = np.ones(L2 * L3, dtype=bool)
    uncovered[:L3] = False  # row k=0
    uncovered[::L3] = False  # col l=0 (every L3-th element starting from 0)
    init_uncovered = int(uncovered.sum())
    print(f"   init uncovered (interior) = {init_uncovered:,}", flush=True)

    # Precompute lift indices for every (prime, coset) ONCE.
    # Memory: total = sum_p L2*L3 = 31 * 25.4M = 786M ints. int32 = 3.1GB. Too much.
    # Instead, precompute per prime ON DEMAND and CACHE the (prime, coset_c) we evaluate.
    # Since we only need each coset's indices ONCE per evaluation, and many cosets, lazy is OK.
    # OPTIMIZATION: do precompute per prime per coset, but only for the prime we're about to pick.
    # Actually: simpler — precompute all cosets once. With int32 array dtype, memory:
    # per prime, total indices across all its cosets = L2*L3 = 25.4M. * 4 bytes = 100MB per prime.
    # 31 primes → 3.1GB. Too much.
    # COMPROMISE: precompute lift only for the SMALLEST nK*nL cosets and lift larger on the fly.
    # OR: precompute per prime as a SINGLE int32 array of length L2*L3 mapping flat_index -> coset_c.
    # Then for each iteration: for each prime not used, mask the prime-array by uncovered,
    # bincount the masked values, find which coset has max count.

    print(">> Precomputing per-prime coset-membership maps (int32 arrays of length L2*L3)...", flush=True)
    # For each prime p, an int32 array `cmap_p[flat_idx] = coset_c_for_that_cell`.
    # The (k, l) coset is determined by 2^k * 3^l mod p.
    # k = K mod d2, l = L mod d3. So cmap_p[K*L3+L] = (2^(K mod d2) * 3^(L mod d3)) mod p.
    prime_cmaps = {}
    for (p, d2, d3) in candidates:
        # Build d2 x d3 base block
        powers2 = np.array([pow(2, k, p) for k in range(d2)], dtype=np.int64)
        powers3 = np.array([pow(3, l, p) for l in range(d3)], dtype=np.int64)
        base = (powers2[:, None] * powers3[None, :]) % p  # shape (d2, d3)
        # Now tile to (L2, L3): K mod d2 -> row index in base; L mod d3 -> col index in base
        # cmap[K, L] = base[K % d2, L % d3]
        K_mod = np.arange(L2) % d2
        L_mod = np.arange(L3) % d3
        cmap_p = base[K_mod[:, None], L_mod[None, :]].astype(np.int32).ravel()
        prime_cmaps[p] = cmap_p
        unique_cosets = len(np.unique(cmap_p))
        # sanity check unique == |<2,3>_p| = lcm(d2,d3)
        assert unique_cosets == lcm(d2, d3), f"p={p} mismatch: {unique_cosets} vs {lcm(d2,d3)}"
    print(f"   precomputed in {time.time()-t0:.1f}s, "
          f"mem ~ {sum(c.nbytes for c in prime_cmaps.values())/1e6:.0f} MB", flush=True)

    print(">> Greedy coset-cover loop...", flush=True)
    chosen = []
    used_primes = set()
    iteration = 0
    while uncovered.any():
        iteration += 1
        best_p = None
        best_c = None
        best_new = 0
        # For each remaining prime, find the coset that hits the most uncovered cells.
        # masked_cmap = cmap_p[uncovered] -> values are coset_c for uncovered cells.
        # bincount(masked_cmap) tells us, per coset_c, how many uncovered cells fall in it.
        for (p, d2, d3) in candidates:
            if p in used_primes:
                continue
            cmap_p = prime_cmaps[p]
            # only count uncovered cells
            masked = cmap_p[uncovered]
            # bincount: counts per coset_c value (coset_c < p)
            counts = np.bincount(masked, minlength=p)
            c_best = int(np.argmax(counts))
            cnt = int(counts[c_best])
            if cnt > best_new:
                best_new = cnt
                best_p = p
                best_c = c_best
        if best_new == 0:
            break
        # Apply: mark covered all flat_idx with cmap_best_p == best_c
        cmap_p = prime_cmaps[best_p]
        # use boolean mask
        cover_mask = (cmap_p == best_c)
        uncovered &= ~cover_mask
        used_primes.add(best_p)
        d2_, d3_ = next((d2_, d3_) for (p_, d2_, d3_) in candidates if p_ == best_p)
        chosen.append({"prime": best_p, "coset_c": best_c, "new": best_new, "iter": iteration,
                       "d2": d2_, "d3": d3_, "lcm": lcm(d2_, d3_)})
        remaining = int(uncovered.sum())
        print(f"   iter {iteration:3d}: p={best_p:6d} (d2={d2_:4d} d3={d3_:4d} lcm={lcm(d2_,d3_):4d}) "
              f"coset c={best_c:6d}  new={best_new:9,d}  remaining={remaining:9,d}", flush=True)
        if iteration > 100:
            print("   safety stop at 100 iterations", flush=True)
            break

    final_uncovered = int(uncovered.sum())
    coverage = 1.0 - final_uncovered / init_uncovered
    covered_count = init_uncovered - final_uncovered
    # overlap analytic estimate
    sum_coset_sizes = sum(L2*L3 / lcm(d2, d3) for (p, d2, d3) in candidates)
    overlap_cells = sum_coset_sizes - covered_count
    overlap_frac = overlap_cells / (L2 * L3)

    print()
    print("================ R4 RESULT ================", flush=True)
    print(f"L2 = L3 = {L2}", flush=True)
    print(f"|candidates| (Pmax={PMAX}) = {len(candidates)}", flush=True)
    print(f"S(M) density sum = {density_sum:.6f}", flush=True)
    print(f"Primes used: {len(chosen)}", flush=True)
    print(f"Initial uncovered (interior): {init_uncovered:,}", flush=True)
    print(f"Final uncovered:              {final_uncovered:,}", flush=True)
    print(f"Coverage fraction:            {coverage:.6f}", flush=True)
    print(f"Sum coset sizes:              {sum_coset_sizes:,.0f}", flush=True)
    print(f"Effective overlap cells:      {overlap_cells:,.0f}", flush=True)
    print(f"Overlap fraction (of torus):  {overlap_frac:.6f}", flush=True)
    if final_uncovered == 0:
        print("VERDICT: FULL 2D INTERIOR COVER ACHIEVED at M=5040.", flush=True)
    else:
        print(f"VERDICT: PLATEAU at {final_uncovered:,} uncovered.", flush=True)

    out = {
        "L2": L2, "L3": L3, "Pmax": PMAX,
        "n_candidates": len(candidates),
        "S_M": density_sum,
        "chosen": chosen,
        "init_uncovered": init_uncovered,
        "final_uncovered": final_uncovered,
        "coverage_fraction": coverage,
        "sum_coset_sizes": sum_coset_sizes,
        "overlap_cells": overlap_cells,
        "overlap_fraction": overlap_frac,
        "verdict": "FULL_COVER" if final_uncovered == 0 else "PLATEAU",
        "elapsed_sec": time.time() - t0,
    }
    with open("step3_r4_result.json", "w") as f:
        json.dump(out, f, indent=2)
    print(f">> Saved (elapsed {time.time()-t0:.1f}s)", flush=True)

if __name__ == "__main__":
    main()
