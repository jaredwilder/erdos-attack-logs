"""
EG203 R14 — variance of coverage under random coset assignment (proxy for random m).

For M=5040 with 31 candidate primes, sample N=200 random coset assignments
(each prime picks a uniformly random coset). Measure coverage of each.

Compare empirical distribution to:
  - mean: 1 - exp(-S(M)) = 0.64 (independence prediction)
  - variance under Poisson approximation: L² · exp(-S) (in cell count)
  - variance EXACT under independence: see derivation below.

If empirical sigma close to Poisson sigma: independence holds, concentration via
  Chebyshev gives P[|X - E[X]| > t·sigma] ≤ 1/t².
If empirical sigma much larger: cells are positively correlated, Poisson too tight.

This tests whether the leap from E[cov] → 1 to ∃ m with cov = 1 is feasible.
"""

import sys
import time
import json
import numpy as np
from sympy import isprime, n_order, primerange
from math import gcd, lcm
import scipy.stats as stats

sys.stdout.reconfigure(line_buffering=True)

L = 5040
PMAX = 200_000
N_SAMPLES = 200

def enumerate_candidates(L2, L3, Pmax):
    out = []
    for p in primerange(5, Pmax + 1):
        if pow(2, L2, p) != 1 or pow(3, L3, p) != 1:
            continue
        d2 = n_order(2, p)
        d3 = n_order(3, p)
        out.append((p, d2, d3))
    return out

def base_coset_labels(p, d2, d3):
    powers2 = np.array([pow(2, k, p) for k in range(d2)], dtype=np.int64)
    powers3 = np.array([pow(3, l, p) for l in range(d3)], dtype=np.int64)
    return (powers2[:, None] * powers3[None, :]) % p

def random_coverage(L, candidates, rng):
    """Random m -> random coset per prime -> measure coverage."""
    uncov = np.ones((L, L), dtype=bool)
    uncov[0, :] = False  # interior masking
    uncov[:, 0] = False
    for (p, d2, d3) in candidates:
        labels = base_coset_labels(p, d2, d3)
        unique_c = sorted(set(int(v) for v in labels.ravel()))
        c_rand = int(rng.choice(unique_c))
        block_match = (labels == c_rand)
        k_mod = np.arange(L) % d2
        l_mod = np.arange(L) % d3
        mask = block_match[k_mod[:, None], l_mod[None, :]]
        uncov &= ~mask
    interior = (L - 1) * (L - 1)
    return 1.0 - int(uncov.sum()) / interior

def main():
    t0 = time.time()
    print(f">> EG203 R14: variance of coverage at M={L}, n_samples={N_SAMPLES}", flush=True)
    cands = enumerate_candidates(L, L, PMAX)
    S = sum(1.0 / lcm(d2, d3) for (p, d2, d3) in cands)
    indep_pred = 1.0 - np.exp(-S)
    print(f"   |candidates| = {len(cands)}  S = {S:.4f}  indep_pred = {indep_pred:.4f}", flush=True)

    rng = np.random.default_rng(seed=20260523)
    print(f">> Sampling {N_SAMPLES} random coset assignments...", flush=True)
    coverages = []
    for i in range(N_SAMPLES):
        cov = random_coverage(L, cands, rng)
        coverages.append(cov)
        if (i + 1) % 20 == 0:
            print(f"   sample {i+1}: cov = {cov:.6f}  running_mean = {np.mean(coverages):.6f}  "
                  f"std = {np.std(coverages):.6f}", flush=True)

    coverages = np.array(coverages)
    print()
    print("================ R14 SUMMARY ================", flush=True)
    print(f"M = {L}, S(M) = {S:.4f}", flush=True)
    print(f"indep mean prediction = {indep_pred:.4f}", flush=True)
    print(f"empirical mean = {np.mean(coverages):.6f}", flush=True)
    print(f"empirical std = {np.std(coverages):.6f}", flush=True)
    print(f"empirical sigma in cell-count = {np.std(coverages * (L-1)**2):.1f} cells", flush=True)
    print(f"empirical min = {np.min(coverages):.6f}", flush=True)
    print(f"empirical max = {np.max(coverages):.6f}", flush=True)
    # Predicted std under Poisson (sigma_cov ≈ sqrt(E[X]) / N where X = covered count)
    # E[X] under random m = L^2 * (1 - prod) = L^2 * indep_pred
    # Under independence, Var[X] = L^2 * indep_pred * (1 - indep_pred) (binomial-ish per cell)
    interior = (L - 1) ** 2
    var_cells_indep = interior * indep_pred * (1 - indep_pred)
    sigma_cells_indep = np.sqrt(var_cells_indep)
    sigma_cov_indep = sigma_cells_indep / interior
    print(f"theoretical std under independence = {sigma_cov_indep:.6f}", flush=True)
    print(f"  (this assumes independent cells; correlation = 0)", flush=True)

    ratio = np.std(coverages) / sigma_cov_indep
    print(f"empirical/theoretical sigma ratio = {ratio:.4f}", flush=True)
    print(f"  (1.0 = independence holds; >>1 = positive correlation; <<1 = anticorrelated)", flush=True)

    # Z-statistic of max - mean
    z_max = (np.max(coverages) - np.mean(coverages)) / np.std(coverages)
    print(f"z-stat of max-cov = {z_max:.3f}  (under indep ~ N(0,1) tail)", flush=True)

    # Histogram quantiles
    qs = np.quantile(coverages, [0.05, 0.25, 0.50, 0.75, 0.95])
    print(f"quantiles 5/25/50/75/95: {qs[0]:.4f}/{qs[1]:.4f}/{qs[2]:.4f}/{qs[3]:.4f}/{qs[4]:.4f}", flush=True)

    out = {
        "M": L, "Pmax": PMAX, "n_samples": N_SAMPLES,
        "S": S, "indep_pred": indep_pred,
        "coverages": [float(c) for c in coverages],
        "empirical_mean": float(np.mean(coverages)),
        "empirical_std": float(np.std(coverages)),
        "empirical_min": float(np.min(coverages)),
        "empirical_max": float(np.max(coverages)),
        "indep_sigma": float(sigma_cov_indep),
        "sigma_ratio": float(ratio),
        "elapsed_sec": time.time() - t0,
    }
    with open("step3_r14_result.json", "w") as f:
        json.dump(out, f, indent=2)
    print(f">> Saved (total {time.time()-t0:.1f}s)", flush=True)

if __name__ == "__main__":
    main()
