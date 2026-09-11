"""
EG203 R8 — LP relaxation upper bound on max-cover at M.

LP set-cover (max-cover variant):
  Variables: x_{p,c} for each (prime p, coset c) in candidate set; y_e for each cell e.
  Maximize sum_e y_e
  Subject to:
    y_e <= sum_{(p,c) covering e} x_{p,c}    (cell-coverage)
    y_e <= 1                                  (cell coverage indicator)
    sum_c x_{p,c} <= 1 per p                  (one coset per prime)
    x_{p,c}, y_e in [0, 1]

LP relaxation gives upper bound on integer max-cover.
If LP_value ≈ greedy: greedy is near-optimal, structural barrier confirmed.
If LP_value >> greedy: algorithmic improvement available; ILP could close more.

Test at M=720 (small, tractable), then M=2520 if M=720 informative.
"""

import sys
import numpy as np
import scipy.sparse as sp
from scipy.optimize import linprog
from sympy import isprime, n_order, primerange
from math import gcd, lcm
import json
import time

sys.stdout.reconfigure(line_buffering=True)

def enumerate_candidates(M, Pmax):
    out = []
    for p in primerange(5, Pmax + 1):
        if p in (2, 3):
            continue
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

def greedy_cover(L, candidates):
    uncov = np.ones((L, L), dtype=bool)
    uncov[0, :] = False
    uncov[:, 0] = False
    used = set()
    chosen = []
    it = 0
    while uncov.any():
        it += 1
        best = (None, None, 0)
        for (p, d2, d3) in candidates:
            if p in used:
                continue
            assert L % d2 == 0 and L % d3 == 0
            cb = uncov.reshape(L // d2, d2, L // d3, d3).sum(axis=(0, 2))
            labels = base_coset_labels(p, d2, d3)
            scores = np.bincount(labels.ravel(), weights=cb.ravel(), minlength=p)
            c_best = int(np.argmax(scores))
            s = float(scores[c_best])
            if s > best[2]:
                best = (p, c_best, s)
        if best[0] is None or best[2] <= 0:
            break
        p_, c_, s_ = best
        d2_, d3_ = next((d2, d3) for (pp, d2, d3) in candidates if pp == p_)
        labels = base_coset_labels(p_, d2_, d3_)
        block_match = (labels == c_)
        k_mod = np.arange(L) % d2_
        l_mod = np.arange(L) % d3_
        mask = block_match[k_mod[:, None], l_mod[None, :]]
        uncov &= ~mask
        used.add(p_)
        chosen.append({"p": p_, "c": c_})
        if it > 200:
            break
    n_uncov = int(uncov.sum())
    interior = (L - 1) * (L - 1)
    return 1.0 - n_uncov / interior, chosen

def solve_lp_at_M(M):
    L = M
    print(f"\n>> LP relaxation at L={L}", flush=True)
    candidates = enumerate_candidates(L, 200000)
    nP = len(candidates)
    print(f"   |candidates| = {nP}", flush=True)
    # Enumerate cosets: variables x_{p,c}, indexed by coset_var_idx
    coset_list = []  # (p, c, d2, d3)
    coset_idx = {}   # (p, c) -> var index
    for (p, d2, d3) in candidates:
        for c in range(p):  # only c values that appear as coset id; we'll filter
            pass
        # actually, enumerate via base_coset_labels:
        labels = base_coset_labels(p, d2, d3)
        unique_c = sorted(set(int(v) for v in labels.ravel()))
        for c in unique_c:
            coset_idx[(p, c)] = len(coset_list)
            coset_list.append({"p": p, "c": c, "d2": d2, "d3": d3, "lcm": lcm(d2, d3)})
    nX = len(coset_list)
    print(f"   total cosets (x variables) = {nX}", flush=True)

    interior_cells = (L - 1) * (L - 1)
    print(f"   interior cells = {interior_cells:,}", flush=True)

    # Build cell-to-coset incidence: for each cell, list of (p, c) covering it.
    # Equivalently: for each (p, c, d2, d3), list of cells.
    # Then form constraints y_e - sum_{(p,c) covering e} x_{p,c} <= 0.
    # And y_e <= 1.
    # And sum_c x_{p,c} <= 1 per p.
    #
    # Variables order: x (nX) then y (n_interior).
    # Number of y vars: n_interior = interior_cells.

    # Map: flat_idx of cell = K*L + L_, with K, L_ in [0, L-1] (we'll skip k=0 row & l=0 col by indexing only interior).
    # For tractability, build SPARSE incidence directly.
    n_interior = interior_cells
    if n_interior > 3_000_000:
        print(f"   ABORT: too many interior cells for LP ({n_interior:,}); pick smaller M.", flush=True)
        return None

    # Build y-index map: cell (K, L_) (K>=1, L_>=1) -> y_idx = (K-1)*(L-1) + (L_-1)
    # Helper to compute cells covered by (p, c): K mod d2 in k_pairs, L mod d3 in l_pairs.
    print(f"   Building sparse constraint matrix...", flush=True)
    t1 = time.time()

    # Constraints:
    # (A) per cell e: y_e - sum_{(p,c) covering e} x_{p,c} <= 0
    # (B) per cell e: y_e <= 1  (handled via bounds)
    # (C) per prime p: sum_c x_{p,c} <= 1
    # Bounds: x in [0, 1], y in [0, 1]

    # Number of (A) constraints: n_interior
    # Number of (C) constraints: nP
    # Total constraints: n_interior + nP

    n_vars = nX + n_interior

    # Build A_ub matrix in COO sparse format.
    # Constraint (A): row r (cell), columns: y_var = nX + cell_idx (coeff +1), x_vars = (p,c) covering (coeff -1)
    # Constraint (C): row r (prime), columns: x_{p,c} for that p (coeff +1)

    rows_A = []
    cols_A = []
    vals_A = []
    b_ub = []

    print(f"   building (A) constraints (cell coverage)...", flush=True)
    # For each (p, c): determine cells covered and add coefficient -1 to those (A) rows.
    # Trick: iterate per (p, c, cells).
    # cell_to_y_idx(K, L_): (K-1)*(L-1) + (L_-1) for K, L_ in [1, L-1]
    for var_idx, info in enumerate(coset_list):
        p, c, d2, d3 = info["p"], info["c"], info["d2"], info["d3"]
        labels = base_coset_labels(p, d2, d3)
        # cells with labels[K%d2, L_%d3] == c
        block_match = (labels == c)
        k_mod_arr = np.arange(L) % d2
        l_mod_arr = np.arange(L) % d3
        mask_2d = block_match[k_mod_arr[:, None], l_mod_arr[None, :]]
        # restrict to interior: K>=1 AND L_>=1
        mask_2d[0, :] = False
        mask_2d[:, 0] = False
        Ks, Ls = np.where(mask_2d)  # cells covered by this (p, c)
        # y_idx for these cells
        y_idx = (Ks - 1) * (L - 1) + (Ls - 1)
        # add A entries
        # row index for cell K, L_ is y_idx (cell_idx)
        rows_A.extend(y_idx.tolist())
        cols_A.extend([var_idx] * len(y_idx))
        vals_A.extend([-1.0] * len(y_idx))

    # Add the +1 * y_e in the (A) row r=cell, col=nX + cell_idx
    for cell_idx in range(n_interior):
        rows_A.append(cell_idx)
        cols_A.append(nX + cell_idx)
        vals_A.append(1.0)
    b_ub.extend([0.0] * n_interior)

    # Constraint (C): per prime sum_c x_{p,c} <= 1
    prime_to_idx = {info["p"]: i for i, info in enumerate(coset_list)}  # not used
    primes_unique = sorted(set(info["p"] for info in coset_list))
    p_to_row = {}
    base_row = n_interior
    for i, p in enumerate(primes_unique):
        p_to_row[p] = base_row + i
    for var_idx, info in enumerate(coset_list):
        rows_A.append(p_to_row[info["p"]])
        cols_A.append(var_idx)
        vals_A.append(1.0)
    b_ub.extend([1.0] * len(primes_unique))

    # Build sparse matrix
    A_ub = sp.coo_matrix((vals_A, (rows_A, cols_A)),
                         shape=(n_interior + len(primes_unique), n_vars)).tocsr()
    b_ub = np.array(b_ub)

    print(f"   A_ub shape: {A_ub.shape}  nnz: {A_ub.nnz:,}", flush=True)
    print(f"   build time: {time.time()-t1:.1f}s", flush=True)

    # Objective: maximize sum_e y_e = minimize -sum_e y_e
    c_obj = np.zeros(n_vars)
    c_obj[nX:] = -1.0  # minimize -y

    # Bounds: x in [0, 1], y in [0, 1]
    bounds = [(0.0, 1.0)] * n_vars

    print(f"   solving LP (HiGHS)...", flush=True)
    t1 = time.time()
    result = linprog(c=c_obj, A_ub=A_ub, b_ub=b_ub, bounds=bounds, method='highs')
    print(f"   solve time: {time.time()-t1:.1f}s", flush=True)
    print(f"   status: {result.message}", flush=True)
    if not result.success:
        return None
    lp_cov_cells = -result.fun  # sum y_e
    lp_cov_frac = lp_cov_cells / n_interior
    print(f"   LP coverage = {lp_cov_cells:,.1f} cells  =  {lp_cov_frac:.6f} fraction", flush=True)

    # Compare to greedy
    g_cov, _ = greedy_cover(L, candidates)
    print(f"   greedy coverage = {g_cov:.6f}", flush=True)
    lift = (lp_cov_frac - g_cov) * 100
    print(f"   LP_lift = +{lift:.2f} pp over greedy", flush=True)

    return {
        "M": M, "n_candidates": nP, "n_cosets": nX, "interior_cells": n_interior,
        "lp_coverage": float(lp_cov_frac), "greedy_coverage": float(g_cov),
        "lift_pp": float(lift), "lp_status": result.message,
    }

def main():
    t0 = time.time()
    print(">> EG203 R8: LP relaxation upper bound on max-cover", flush=True)

    results = {}
    for M in [144, 720, 2520]:
        try:
            r = solve_lp_at_M(M)
            if r:
                results[f"M={M}"] = r
        except Exception as e:
            print(f"   ERROR at M={M}: {e}", flush=True)

    print()
    print("================ R8 SUMMARY ================", flush=True)
    print(f"{'M':>6} {'|cand|':>8} {'cosets':>8} {'cells':>10} "
          f"{'greedy':>10} {'LP':>10} {'lift_pp':>10}", flush=True)
    for key, r in results.items():
        print(f"{r['M']:>6} {r['n_candidates']:>8} {r['n_cosets']:>8} {r['interior_cells']:>10,} "
              f"{r['greedy_coverage']:>10.4f} {r['lp_coverage']:>10.4f} {r['lift_pp']:>+10.2f}", flush=True)

    out = {"results": results, "elapsed_sec": time.time() - t0}
    with open("step3_r8_result.json", "w") as f:
        json.dump(out, f, indent=2)
    print(f">> Saved (total {time.time()-t0:.1f}s)", flush=True)

if __name__ == "__main__":
    main()
