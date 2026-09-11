"""
EG203 R22 — LP relaxation + integer programming at M=144.

Via scipy.optimize.milp (HiGHS):
  Max-cover LP relaxation: continuous y_e, x_{p,c} in [0, 1].
  Max-cover ILP: integer x, y in {0, 1}.

Compare LP / ILP / greedy values. LP >= ILP >= greedy. If gap is small,
greedy is tight; if large, algorithmic improvement possible.
"""

import sys
import time
import json
import numpy as np
import scipy.sparse as sp
from scipy.optimize import milp, LinearConstraint, Bounds
from sympy import isprime, n_order, primerange
from math import gcd, lcm

sys.stdout.reconfigure(line_buffering=True)

M = 144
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

def main():
    t0 = time.time()
    print(f">> EG203 R22: LP + ILP at M={M}", flush=True)
    cands = enumerate_candidates(M, PMAX)
    print(f"   |candidates| = {len(cands)}", flush=True)

    L = M
    # Enumerate cosets per prime.
    coset_list = []  # (p_idx, c, d2, d3, p) for each unique (p, c)
    cosets_by_prime = {}
    for p_idx, (p, d2, d3) in enumerate(cands):
        labels = base_coset_labels(p, d2, d3)
        unique_c = sorted(set(int(v) for v in labels.ravel()))
        cosets_by_prime[p] = unique_c
        for c in unique_c:
            coset_list.append({"p_idx": p_idx, "c": c, "d2": d2, "d3": d3, "p": p})
    nX = len(coset_list)
    print(f"   total coset variables (x) = {nX}", flush=True)

    interior_n = (L - 1) ** 2
    nY = interior_n
    print(f"   interior cells (y vars) = {nY}", flush=True)
    nV = nX + nY
    print(f"   total variables = {nV}", flush=True)

    # Build constraints.
    # (A) per cell: y_e - sum_{(p,c) covering e} x_{p,c} <= 0
    # (B) per cell: y_e <= 1 (handled by bounds)
    # (C) per prime: sum_c x_{p,c} <= 1 (don't use multiple cosets from same prime)

    print(">> Building cell-coverage constraint matrix...", flush=True)
    t1 = time.time()
    rows = []
    cols = []
    vals = []
    # Cell to row index: (K-1)*(L-1) + (L_-1)
    for var_idx, entry in enumerate(coset_list):
        p, c, d2, d3 = entry["p"], entry["c"], entry["d2"], entry["d3"]
        labels = base_coset_labels(p, d2, d3)
        block_match = (labels == c)
        k_mod = np.arange(L) % d2
        l_mod = np.arange(L) % d3
        mask = block_match[k_mod[:, None], l_mod[None, :]]
        mask[0, :] = False
        mask[:, 0] = False
        Ks, Ls = np.where(mask)
        y_idx = (Ks - 1) * (L - 1) + (Ls - 1)
        rows.extend(y_idx.tolist())
        cols.extend([var_idx] * len(y_idx))
        vals.extend([-1.0] * len(y_idx))
    # +1 * y_e for each cell
    for cell_idx in range(nY):
        rows.append(cell_idx)
        cols.append(nX + cell_idx)
        vals.append(1.0)
    A_cells = sp.coo_matrix((vals, (rows, cols)), shape=(nY, nV))
    print(f"   cell-coverage matrix shape {A_cells.shape}, nnz {A_cells.nnz:,} "
          f"({time.time()-t1:.1f}s)", flush=True)

    # Per-prime constraint
    rows = []
    cols = []
    vals = []
    n_primes = len(cands)
    for var_idx, entry in enumerate(coset_list):
        rows.append(entry["p_idx"])
        cols.append(var_idx)
        vals.append(1.0)
    A_primes = sp.coo_matrix((vals, (rows, cols)), shape=(n_primes, nV))
    print(f"   prime-budget matrix shape {A_primes.shape}", flush=True)

    # Combined A_ub * v <= b_ub
    A_ub = sp.vstack([A_cells.tocsr(), A_primes.tocsr()]).tocsr()
    b_ub = np.concatenate([np.zeros(nY), np.ones(n_primes)])

    # Bounds: 0 <= x, y <= 1
    lb = np.zeros(nV)
    ub = np.ones(nV)

    # Objective: maximize sum y -> minimize -sum y
    c_obj = np.zeros(nV)
    c_obj[nX:] = -1.0

    print(">> Solving LP relaxation (continuous)...", flush=True)
    t1 = time.time()
    constraints = LinearConstraint(A_ub, ub=b_ub)
    bounds = Bounds(lb, ub)
    # LP: all continuous
    integrality_lp = np.zeros(nV)
    result_lp = milp(c=c_obj, constraints=constraints, bounds=bounds, integrality=integrality_lp,
                     options={"time_limit": 120})
    print(f"   LP elapsed {time.time()-t1:.1f}s, status: {result_lp.message}", flush=True)
    if result_lp.success:
        lp_cells = -result_lp.fun
        lp_frac = lp_cells / interior_n
        print(f"   LP value: {lp_cells:.2f} cells = {lp_frac:.6f} coverage", flush=True)
    else:
        lp_cells = None
        lp_frac = None

    print(">> Solving ILP (integer)...", flush=True)
    t1 = time.time()
    integrality_ilp = np.ones(nV)  # all integer (binary since bounded [0,1])
    result_ilp = milp(c=c_obj, constraints=constraints, bounds=bounds, integrality=integrality_ilp,
                      options={"time_limit": 600, "disp": False})
    print(f"   ILP elapsed {time.time()-t1:.1f}s, status: {result_ilp.message}", flush=True)
    if result_ilp.success:
        ilp_cells = -result_ilp.fun
        ilp_frac = ilp_cells / interior_n
        print(f"   ILP value: {ilp_cells:.2f} cells = {ilp_frac:.6f} coverage", flush=True)
    else:
        ilp_cells = None
        ilp_frac = None

    print()
    print("================ R22 RESULT ================", flush=True)
    print(f"M = {M}, |primes| = {len(cands)}, interior cells = {interior_n}", flush=True)
    print(f"greedy (R6): 0.5703", flush=True)
    if lp_frac is not None:
        print(f"LP relaxation: {lp_frac:.6f}", flush=True)
    if ilp_frac is not None:
        print(f"ILP (exact integer): {ilp_frac:.6f}", flush=True)
    if lp_frac and ilp_frac:
        print(f"integrality gap: {lp_frac - ilp_frac:.6f}", flush=True)
        print(f"ILP - greedy: {ilp_frac - 0.5703:.6f}", flush=True)

    out = {
        "M": M, "n_primes": len(cands), "interior_n": interior_n,
        "lp_coverage": float(lp_frac) if lp_frac is not None else None,
        "ilp_coverage": float(ilp_frac) if ilp_frac is not None else None,
        "greedy_coverage_ref": 0.5703,
        "elapsed_sec": time.time() - t0,
    }
    with open("step3_r22_result.json", "w") as f:
        json.dump(out, f, indent=2)
    print(f">> Saved (total {time.time()-t0:.1f}s)", flush=True)

if __name__ == "__main__":
    main()
