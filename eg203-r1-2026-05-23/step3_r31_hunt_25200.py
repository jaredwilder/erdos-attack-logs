"""
EG203 R31 — intensive hunt at M=25200 (sub-G predicted PERMIT zone).

Goal: find m minimizing X (uncovered cells) via aggressive multi-swap.
If we can drive X below sub-G prediction floor, evidence for EG203 existence.
"""

import sys
import time
import json
import numpy as np
from sympy import n_order, primerange, mod_inverse
from sympy.ntheory.modular import crt
from math import gcd, lcm

sys.stdout.reconfigure(line_buffering=True)

M = 25200
PMAX = 200_000
N_TRIES = 50  # Random starts
N_SWAPS = 100  # Max swaps per try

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

def coset_mask_full(p, d2, d3, c, L):
    labels = base_coset_labels(p, d2, d3)
    block = (labels == c)
    k_mod = np.arange(L) % d2
    l_mod = np.arange(L) % d3
    return block[k_mod[:, None], l_mod[None, :]]

def compute_X_from_assignment(M, assignment, candidates):
    L = M
    uncov = np.ones((L, L), dtype=bool)
    uncov[0, :] = False
    uncov[:, 0] = False
    for (p, d2, d3) in candidates:
        c = assignment[p]
        m_mask = coset_mask_full(p, d2, d3, c, L)
        uncov &= ~m_mask
    return int(uncov.sum())

def greedy_assignment(M, candidates):
    L = M
    uncov = np.ones((L, L), dtype=bool)
    uncov[0, :] = False
    uncov[:, 0] = False
    assignment = {}
    used = set()
    while uncov.any():
        best = (None, None, 0)
        for (p, d2, d3) in candidates:
            if p in used:
                continue
            cb = uncov.reshape(L // d2, d2, L // d3, d3).sum(axis=(0, 2))
            labels = base_coset_labels(p, d2, d3)
            scores = np.bincount(labels.ravel(), weights=cb.ravel(), minlength=p)
            c_best = int(np.argmax(scores))
            s = float(scores[c_best])
            if s > best[2]:
                best = (p, c_best, s)
        if best[0] is None or best[2] <= 0:
            break
        p_, c_, _ = best
        d2_, d3_ = next((d2, d3) for (pp, d2, d3) in candidates if pp == p_)
        m_mask = coset_mask_full(p_, d2_, d3_, c_, L)
        uncov &= ~m_mask
        used.add(p_)
        assignment[p_] = c_
    return assignment, int(uncov.sum())

def main():
    t0 = time.time()
    print(f">> EG203 R31: intensive hunt at M={M}", flush=True)
    cands = enumerate_candidates(M, PMAX)
    print(f"   |candidates| = {len(cands)}", flush=True)

    # Get greedy baseline
    print(">> Greedy baseline...", flush=True)
    t1 = time.time()
    greedy_assign, greedy_X = greedy_assignment(M, cands)
    print(f"   greedy X = {greedy_X}  ({time.time()-t1:.1f}s)", flush=True)

    # Try N_TRIES random starts, with multi-swap local search
    print(f">> Random multi-swap search with {N_TRIES} starts...", flush=True)
    rng = np.random.default_rng(seed=20260523)
    best_X = greedy_X
    best_assign = dict(greedy_assign)
    t1 = time.time()
    for try_idx in range(N_TRIES):
        # Random initial assignment
        assignment = {}
        for (p, d2, d3) in cands:
            labels = base_coset_labels(p, d2, d3)
            unique_c = sorted(set(int(v) for v in labels.ravel()))
            assignment[p] = unique_c[int(rng.choice(len(unique_c)))]
        # Compute X
        cur_X = compute_X_from_assignment(M, assignment, cands)
        # Multi-swap improvement
        improved = True
        swap_count = 0
        while improved and swap_count < N_SWAPS:
            improved = False
            for (p, d2, d3) in cands:
                labels = base_coset_labels(p, d2, d3)
                unique_c = sorted(set(int(v) for v in labels.ravel()))
                c_orig = assignment[p]
                best_alt = c_orig
                best_alt_X = cur_X
                for c_alt in unique_c:
                    if c_alt == c_orig:
                        continue
                    assignment[p] = c_alt
                    new_X = compute_X_from_assignment(M, assignment, cands)
                    if new_X < best_alt_X:
                        best_alt_X = new_X
                        best_alt = c_alt
                if best_alt != c_orig and best_alt_X < cur_X:
                    assignment[p] = best_alt
                    cur_X = best_alt_X
                    improved = True
                    swap_count += 1
                else:
                    assignment[p] = c_orig
            if not improved:
                break
        if cur_X < best_X:
            best_X = cur_X
            best_assign = dict(assignment)
            print(f"   try {try_idx+1}: NEW BEST X = {cur_X}  ({time.time()-t1:.1f}s)", flush=True)
        if (try_idx + 1) % 10 == 0:
            interior_n = (M - 1) ** 2
            print(f"   tries {try_idx+1}/{N_TRIES}: best X = {best_X} ({best_X/interior_n:.4f}), "
                  f"current try X = {cur_X}  ({time.time()-t1:.1f}s)", flush=True)
        if time.time() - t1 > 600:
            print(f"   time limit reached at try {try_idx+1}", flush=True)
            break

    interior_n = (M - 1) ** 2
    print()
    print("================ R31 RESULT ================", flush=True)
    print(f"M = {M}, interior cells = {interior_n}", flush=True)
    print(f"greedy X = {greedy_X} ({greedy_X/interior_n:.6f})", flush=True)
    print(f"BEST X found = {best_X} ({best_X/interior_n:.6f})", flush=True)
    print(f"improvement over greedy: {greedy_X - best_X} cells = {(greedy_X - best_X)/interior_n*100:.4f} pp", flush=True)

    out = {
        "M": M, "interior_n": interior_n,
        "greedy_X": greedy_X, "best_X": best_X,
        "improvement_pp": (greedy_X - best_X) / interior_n * 100,
        "elapsed_sec": time.time() - t0,
    }
    with open("step3_r31_result.json", "w") as f:
        json.dump(out, f, indent=2)
    print(f">> Saved (total {time.time()-t0:.1f}s)", flush=True)

if __name__ == "__main__":
    main()
