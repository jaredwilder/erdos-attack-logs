"""
EG203 R36 — direct MGF computation to test sub-Gaussian.

For small M (say M=60, 144), compute MGF of X under random m via:
  1. Enumerate all CRT classes via direct iteration over coset choices.
  2. For each, compute X exactly.
  3. Estimate MGF E[exp(lambda X)].
  4. Compare to e^{lambda mu + lambda^2 sigma^2/2}.
  5. If MGF_empirical <= Gaussian, sub-Gaussian CONFIRMED at this M.

This gives EMPIRICAL evidence (not proof) for sub-Gaussian behavior.
For RIGOROUS proof, we'd need this to hold for ALL lambda > 0 universally.
"""

import sys
import time
import json
import numpy as np
from sympy import n_order, primerange
from math import lcm, log, exp, sqrt
from itertools import product as iproduct

sys.stdout.reconfigure(line_buffering=True)

M = 60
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
    print(f">> EG203 R36: MGF/sub-Gaussian test at M={M}", flush=True)
    cands = enumerate_candidates(M, PMAX)
    print(f"   |candidates| = {len(cands)}", flush=True)

    # Build full cell-coset matrix
    L = M
    cell_cosets = np.zeros((L, L, len(cands)), dtype=np.int32)
    lcms = []
    unique_cs = []
    for i, (p, d2, d3) in enumerate(cands):
        labels = base_coset_labels(p, d2, d3)
        k_mod = np.arange(L) % d2
        l_mod = np.arange(L) % d3
        cell_cosets[:, :, i] = labels[k_mod[:, None], l_mod[None, :]]
        lcms.append(lcm(d2, d3))
        unique_cs.append(sorted(set(int(v) for v in labels.ravel())))

    # Total combinations
    n_combos = 1
    for ucs in unique_cs:
        n_combos *= len(ucs)
    print(f"   total CRT classes (combinations) = {n_combos:,}", flush=True)
    if n_combos > 10_000_000:
        print(f"   too many; aborting", flush=True)
        return

    interior_mask = np.ones((L, L), dtype=bool)
    interior_mask[0, :] = False
    interior_mask[:, 0] = False
    interior_n = int(interior_mask.sum())

    # Enumerate ALL CRT classes, compute X each
    print(">> Enumerating ALL CRT classes...", flush=True)
    X_values = np.zeros(n_combos, dtype=np.int64)
    t1 = time.time()
    for idx, combo in enumerate(iproduct(*unique_cs)):
        # combo[i] = chosen coset c for prime i
        # X = #cells where NONE of cell_cosets[..., i] == combo[i]
        uncov = interior_mask.copy()
        for i, c in enumerate(combo):
            uncov &= (cell_cosets[:, :, i] != c)
        X_values[idx] = int(uncov.sum())
        if (idx + 1) % 50000 == 0:
            print(f"   processed {idx+1}/{n_combos}, X range so far: [{X_values[:idx+1].min()}, {X_values[:idx+1].max()}]  ({time.time()-t1:.1f}s)", flush=True)

    mu = float(X_values.mean())
    sigma2 = float(X_values.var())
    sigma = sqrt(sigma2)
    mom4 = float(((X_values - mu) ** 4).mean())
    kurt = mom4 / sigma**4 - 3 if sigma > 0 else 0

    print()
    print("================ R36 RESULT ================", flush=True)
    print(f"M = {M}, |classes| = {n_combos}", flush=True)
    print(f"mu = {mu:.4f}, sigma = {sigma:.4f}", flush=True)
    print(f"min X = {X_values.min()}, max X = {X_values.max()}", flush=True)
    print(f"#classes with X = 0: {int((X_values == 0).sum())}", flush=True)
    print(f"#classes with X = 1: {int((X_values == 1).sum())}", flush=True)
    print(f"#classes with X <= mu/2: {int((X_values <= mu/2).sum())}", flush=True)
    print(f"#classes with X <= 1: {int((X_values <= 1).sum())}", flush=True)
    print(f"empirical kurtosis = {kurt:.4f}", flush=True)

    # MGF check: for several lambda values, compute E[exp(lambda X)] empirically
    print()
    print(">> MGF check (sub-Gaussian condition):", flush=True)
    print("   For each lambda, compare log E[exp(lambda(X-mu))] to lambda^2 sigma^2/2", flush=True)
    for lam in [0.001, 0.005, 0.01, 0.05, 0.1, 0.5, 1.0]:
        log_mgf = log(float(np.exp(lam * (X_values - mu)).mean()))
        gaussian_bound = lam**2 * sigma2 / 2
        ratio = log_mgf / gaussian_bound if gaussian_bound > 0 else None
        print(f"   lambda = {lam:>8.3f}: log MGF = {log_mgf:.6f}, "
              f"Gaussian bound = {gaussian_bound:.6f}, "
              f"ratio = {ratio:.4f}  "
              f"{'sub-G' if ratio <= 1 else 'super-G'}", flush=True)

    # For each X value, count classes
    print()
    print(">> X distribution (rare tail):", flush=True)
    sorted_X = np.sort(X_values)
    n_show = min(20, len(sorted_X))
    print(f"   smallest 20 X values: {sorted_X[:n_show].tolist()}", flush=True)

    # Find m with min X
    min_idx = int(np.argmin(X_values))
    # Get the combo for min_idx
    min_combo = []
    rem = min_idx
    for ucs in reversed(unique_cs):
        n = len(ucs)
        min_combo.append(ucs[rem % n])
        rem //= n
    min_combo.reverse()
    print(f"   m-combo achieving min X = {sorted_X[0]}: {list(zip([p for (p,_,_) in cands], min_combo))}", flush=True)

    # If any m gives X = 0 at this M: EG203 EXPLICITLY HOLDS at M
    if X_values.min() == 0:
        print(f"\n>> EG203 EXPLICITLY HOLDS at M={M} !!!", flush=True)
        print(f"   Some m gives X = 0 (full cover of interior).", flush=True)
    else:
        print(f"\n>> EG203 FAILS at M={M} (min X = {X_values.min()} > 0)", flush=True)

    out = {
        "M": M, "n_classes": n_combos,
        "mu": mu, "sigma": sigma, "kurtosis": kurt,
        "min_X": int(X_values.min()), "max_X": int(X_values.max()),
        "n_classes_with_X_0": int((X_values == 0).sum()),
        "smallest_20_X": sorted_X[:20].tolist(),
        "elapsed_sec": time.time() - t0,
    }
    with open("step3_r36_result.json", "w") as f:
        json.dump(out, f, indent=2)
    print(f">> Saved (total {time.time()-t0:.1f}s)", flush=True)

if __name__ == "__main__":
    main()
