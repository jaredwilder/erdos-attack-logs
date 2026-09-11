"""
EG203 R6 — coverage scaling: greedy coset-cover across HCN-style M values.

For each M in sequence, measure:
  - |P(M)| (candidate prime count)
  - S(M) density sum
  - greedy coverage fraction C(M)
  - independence prediction 1 - exp(-S)
  - greedy edge over independence

Memory-efficient: uncovered as 2D bool array shape (L, L); no per-prime cmap precompute.
For each iteration, per prime: count_block = uncovered.reshape(L/d2, d2, L/d3, d3).sum(axis=(0,2))
yielding shape (d2, d3) count per (k mod d2, l mod d3) cell. Then bincount-style aggregation by coset c.
"""

import sys
from sympy import isprime, n_order, primerange
from math import gcd, lcm
import numpy as np
import json
import time

sys.stdout.reconfigure(line_buffering=True)

PMAX = 200000
M_SEQUENCE = [144, 720, 2520, 5040, 10080, 25200]

def enumerate_candidates(M, Pmax):
    out = []
    for p in primerange(5, Pmax + 1):
        if p in (2, 3):
            continue
        if pow(2, M, p) != 1:
            continue
        if pow(3, M, p) != 1:
            continue
        d2 = n_order(2, p)
        d3 = n_order(3, p)
        out.append((p, d2, d3))
    return out

def base_coset_labels(p, d2, d3):
    """Return (d2, d3) integer array where entry[k, l] = (2^k * 3^l) mod p (coset id)."""
    powers2 = np.array([pow(2, k, p) for k in range(d2)], dtype=np.int64)
    powers3 = np.array([pow(3, l, p) for l in range(d3)], dtype=np.int64)
    return (powers2[:, None] * powers3[None, :]) % p

def greedy_cover_at_M(M, candidates, log_iters=False):
    L = M
    interior_cells_count = (L - 1) * (L - 1)

    # 2D bool array, shape (L, L). True = uncovered. Mark interior only (exclude k=0 row, l=0 col).
    uncov = np.ones((L, L), dtype=bool)
    uncov[0, :] = False  # row k=0
    uncov[:, 0] = False  # col l=0

    chosen = []
    used = set()
    it = 0
    while uncov.any():
        it += 1
        best = (None, None, 0)  # (p, c, score)
        for (p, d2, d3) in candidates:
            if p in used:
                continue
            # reshape: uncov is (L, L). Want sum over each (k mod d2, l mod d3) cell.
            # Method: reshape uncov into (L//d2, d2, L//d3, d3), sum over axes 0 and 2.
            assert L % d2 == 0 and L % d3 == 0
            cb = uncov.reshape(L // d2, d2, L // d3, d3).sum(axis=(0, 2))  # shape (d2, d3)
            labels = base_coset_labels(p, d2, d3)  # shape (d2, d3), int values mod p
            # For each coset c, score = sum over (k, l) where labels[k, l] == c of cb[k, l]
            # Use np.bincount with weights:
            scores = np.bincount(labels.ravel(), weights=cb.ravel(), minlength=p)
            c_best = int(np.argmax(scores))
            s = float(scores[c_best])
            if s > best[2]:
                best = (p, c_best, s)
        if best[0] is None or best[2] <= 0:
            break
        p_, c_, s_ = best
        # find d2, d3 for the chosen prime
        d2_, d3_ = next((d2, d3) for (pp, d2, d3) in candidates if pp == p_)
        # mark covered: cells with labels[K mod d2, L mod d3] == c
        labels = base_coset_labels(p_, d2_, d3_)
        # Apply via broadcasting: mask = (labels[K%d2, L%d3] == c_best)
        # K mod d2 array of shape (L,) tiled across columns
        # L mod d3 array of shape (L,) tiled across rows
        # Build mask_2d (L, L)
        k_mod = np.arange(L) % d2_
        l_mod = np.arange(L) % d3_
        # mask_2d[K, L] = labels[k_mod[K], l_mod[L]] == c_best
        # vectorized via fancy indexing
        block_match = (labels == c_)  # shape (d2, d3)
        # tile block_match to (L, L)
        mask_2d = block_match[k_mod[:, None], l_mod[None, :]]
        uncov &= ~mask_2d
        used.add(p_)
        rem = int(uncov.sum())
        chosen.append({"prime": p_, "coset": c_, "score": s_, "iter": it,
                       "d2": d2_, "d3": d3_, "lcm": lcm(d2_, d3_), "remaining": rem})
        if log_iters:
            print(f"      iter {it:3d}: p={p_:6d} (lcm={lcm(d2_,d3_):4d}) c={c_:6d} "
                  f"new={int(s_):,} remaining={rem:,}", flush=True)
        if it > 500:
            print("      safety stop", flush=True)
            break

    final_uncov = int(uncov.sum())
    coverage = 1.0 - final_uncov / interior_cells_count if interior_cells_count > 0 else 0.0
    return {
        "M": M,
        "n_primes_used": len(chosen),
        "iterations": it,
        "interior_cells": interior_cells_count,
        "final_uncovered": final_uncov,
        "coverage_fraction": coverage,
        "chosen_summary": [{"p": c["prime"], "c": c["coset"], "lcm": c["lcm"]} for c in chosen[:5]] +
                          ([{"...": f"and {len(chosen)-5} more"}] if len(chosen) > 5 else []),
    }

def main():
    t0 = time.time()
    print(f">> EG203 R6: coverage scaling, M in {M_SEQUENCE}, Pmax={PMAX}", flush=True)
    print()

    rows = []
    for M in M_SEQUENCE:
        print(f">> M = {M:,}", flush=True)
        cands = enumerate_candidates(M, PMAX)
        S = sum(1.0 / lcm(d2, d3) for (p, d2, d3) in cands)
        indep_pred = 1.0 - np.exp(-S)
        print(f"   |candidates| = {len(cands)}", flush=True)
        print(f"   S(M) = {S:.6f}  indep_pred = {indep_pred:.4f}", flush=True)
        tM = time.time()
        log_iters = (M >= 5040)  # log per-iter for the larger problems
        result = greedy_cover_at_M(M, cands, log_iters=log_iters)
        result["S_M"] = S
        result["indep_pred"] = indep_pred
        result["n_candidates"] = len(cands)
        result["elapsed_sec"] = time.time() - tM
        print(f"   coverage = {result['coverage_fraction']:.6f}  "
              f"(greedy vs indep: +{(result['coverage_fraction']-indep_pred)*100:.2f} pp)  "
              f"used {result['n_primes_used']} primes  ({result['elapsed_sec']:.1f}s)", flush=True)
        rows.append(result)
        print(flush=True)

    print()
    print("================ R6 SUMMARY ================", flush=True)
    print(f"{'M':>10} {'|cand|':>8} {'S(M)':>8} {'indep_pred':>11} {'greedy_cov':>11} {'edge_pp':>8}", flush=True)
    for r in rows:
        edge = (r['coverage_fraction'] - r['indep_pred']) * 100
        print(f"{r['M']:>10,} {r['n_candidates']:>8d} {r['S_M']:>8.4f} {r['indep_pred']:>11.4f} "
              f"{r['coverage_fraction']:>11.4f} {edge:>+7.2f}", flush=True)

    # Trajectory diagnostic
    covs = [r['coverage_fraction'] for r in rows]
    if max(covs) >= 0.95:
        verdict = "APPROACHING_1"
    elif covs[-1] > covs[0] * 1.2:
        verdict = "GROWING_BELOW_1"
    elif abs(covs[-1] - covs[0]) < 0.05:
        verdict = "FLAT_PLATEAU"
    else:
        verdict = "SLOW_GROWTH"
    print()
    print(f"VERDICT: {verdict}", flush=True)
    print(f"  C(min M={rows[0]['M']}) = {rows[0]['coverage_fraction']:.4f}", flush=True)
    print(f"  C(max M={rows[-1]['M']}) = {rows[-1]['coverage_fraction']:.4f}", flush=True)
    print(f"  delta = {(rows[-1]['coverage_fraction']-rows[0]['coverage_fraction'])*100:+.2f} pp "
          f"across {len(rows)} M values", flush=True)

    out = {
        "Pmax": PMAX,
        "M_sequence": M_SEQUENCE,
        "rows": rows,
        "verdict": verdict,
        "total_elapsed_sec": time.time() - t0,
    }
    with open("step3_r6_result.json", "w") as f:
        json.dump(out, f, indent=2)
    print(f">> Saved (total {time.time()-t0:.1f}s)", flush=True)

if __name__ == "__main__":
    main()
