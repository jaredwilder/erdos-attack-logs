"""
EG203 R26 — empirical 4th moment of X at M=720.

Sample random coset assignments (= random m mod prod_primes).
For each sample, compute coverage / uncovered count exactly on full torus.
Then estimate E[X^4], central 4th moment, kurtosis.

Apply 4th-moment Markov: P[X = 0] = P[X - mu <= -mu] <= E[(X-mu)^4] / mu^4.

If 4th-moment bound is much tighter than Chebyshev (Var/mu^2), it provides
information about the existence question.
"""

import sys
import time
import json
import numpy as np
from sympy import isprime, n_order, primerange
from math import gcd, lcm

sys.stdout.reconfigure(line_buffering=True)

M = 720
PMAX = 200_000
N_SAMPLES = 400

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

def random_uncov_count(L, cands, rng, prime_block_masks):
    """Sample random coset for each prime, return uncov cell count."""
    uncov = np.ones((L, L), dtype=bool)
    uncov[0, :] = False
    uncov[:, 0] = False
    for (p, d2, d3, masks_per_coset) in prime_block_masks:
        c_rand = int(rng.choice(len(masks_per_coset)))
        uncov &= ~masks_per_coset[c_rand]
    return int(uncov.sum())

def main():
    t0 = time.time()
    print(f">> EG203 R26: 4th moment at M={M}, N={N_SAMPLES} samples", flush=True)
    cands = enumerate_candidates(M, M, PMAX)
    L = M
    print(f"   |candidates| = {len(cands)}", flush=True)

    # Precompute masks per prime per coset
    print(">> Precomputing per-prime masks...", flush=True)
    prime_block_masks = []
    for (p, d2, d3) in cands:
        labels = base_coset_labels(p, d2, d3)
        unique_c = sorted(set(int(v) for v in labels.ravel()))
        masks = []
        k_mod = np.arange(L) % d2
        l_mod = np.arange(L) % d3
        for c in unique_c:
            block = (labels == c)
            mask = block[k_mod[:, None], l_mod[None, :]]
            masks.append(mask)
        prime_block_masks.append((p, d2, d3, masks))
    print(f"   precomputed", flush=True)

    rng = np.random.default_rng(seed=20260523)
    X_samples = np.zeros(N_SAMPLES, dtype=np.int64)
    t1 = time.time()
    for i in range(N_SAMPLES):
        X_samples[i] = random_uncov_count(L, cands, rng, prime_block_masks)
        if (i + 1) % 50 == 0:
            print(f"   sample {i+1}/{N_SAMPLES}: X = {X_samples[i]}, "
                  f"mean = {X_samples[:i+1].mean():.1f}, "
                  f"min = {X_samples[:i+1].min()}, max = {X_samples[:i+1].max()}  "
                  f"({time.time()-t1:.1f}s)", flush=True)

    interior_n = (L - 1) ** 2
    mu = float(X_samples.mean())
    var = float(X_samples.var())
    sd = float(X_samples.std())
    # Central moments
    deviations = X_samples - mu
    mom4 = float((deviations ** 4).mean())
    mom3 = float((deviations ** 3).mean())
    kurtosis_excess = mom4 / var**2 - 3 if var > 0 else 0
    skewness = mom3 / var**1.5 if var > 0 else 0

    # 4th moment Markov bound on P[X = 0]:
    # P[X = 0] = P[X - mu <= -mu] <= P[|X - mu| >= mu] <= mom4 / mu^4
    mom4_markov_upper = mom4 / mu**4 if mu > 0 else 1.0
    chebyshev_upper = var / mu**2 if mu > 0 else 1.0

    print()
    print("================ R26 RESULT ================", flush=True)
    print(f"M = {M}, n_samples = {N_SAMPLES}", flush=True)
    print(f"X (uncov count) statistics:", flush=True)
    print(f"  mean = {mu:.2f}  ({mu/interior_n:.6f} of {interior_n} cells)", flush=True)
    print(f"  std = {sd:.2f}", flush=True)
    print(f"  min observed = {X_samples.min()}", flush=True)
    print(f"  max observed = {X_samples.max()}", flush=True)
    print(f"  variance = {var:.2f}", flush=True)
    print(f"  central 3rd moment (skewness * sigma^3) = {mom3:.4e}", flush=True)
    print(f"  central 4th moment = {mom4:.4e}", flush=True)
    print(f"  skewness = {skewness:.4f}", flush=True)
    print(f"  excess kurtosis = {kurtosis_excess:.4f}  (0=Gaussian, >0=heavy tails)", flush=True)
    print()
    print(f"4th-moment Markov upper on P[X=0]: mom4/mu^4 = {mom4_markov_upper:.4e}", flush=True)
    print(f"Chebyshev (2nd-moment) upper on P[X=0]: var/mu^2 = {chebyshev_upper:.4e}", flush=True)
    if mom4_markov_upper < chebyshev_upper:
        print(f"4TH MOMENT TIGHTER by factor {chebyshev_upper / mom4_markov_upper:.2f}x", flush=True)
    else:
        print(f"Chebyshev tighter (4th doesn't help)", flush=True)

    # Cell-count coverage:
    print()
    print(f"min coverage observed (max in samples): {X_samples.min()/interior_n:.6f}", flush=True)
    print(f"  -- corresponds to (interior - min_X) / interior cells covered", flush=True)

    out = {
        "M": M, "n_samples": N_SAMPLES,
        "mu": mu, "var": var, "sd": sd,
        "min_X": int(X_samples.min()), "max_X": int(X_samples.max()),
        "central_3rd": mom3, "central_4th": mom4,
        "skewness": skewness, "excess_kurtosis": kurtosis_excess,
        "mom4_markov_upper": mom4_markov_upper,
        "chebyshev_upper": chebyshev_upper,
        "tighter_factor": chebyshev_upper / mom4_markov_upper if mom4_markov_upper > 0 else None,
        "elapsed_sec": time.time() - t0,
    }
    with open("step3_r26_result.json", "w") as f:
        json.dump(out, f, indent=2)
    print(f">> Saved (total {time.time()-t0:.1f}s)", flush=True)

if __name__ == "__main__":
    main()
