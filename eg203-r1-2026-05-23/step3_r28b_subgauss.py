"""
EG203 R28b — sub-Gaussian verification at M=5040.

Memory-efficient: compute coset masks on demand per sample.
"""

import sys
import time
import json
import numpy as np
from sympy import n_order, primerange
from math import gcd, lcm, exp, log

sys.stdout.reconfigure(line_buffering=True)

M = 5040
PMAX = 200_000
N_SAMPLES = 100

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

def main():
    t0 = time.time()
    print(f">> EG203 R28b: sub-Gaussian at M={M}, N={N_SAMPLES} samples", flush=True)
    cands = enumerate_candidates(M, M, PMAX)
    L = M
    print(f"   |candidates| = {len(cands)}", flush=True)

    # Pre-store: per prime, the (d2, d3) and labels and unique_c list.
    prime_data = []
    for (p, d2, d3) in cands:
        labels = base_coset_labels(p, d2, d3)
        unique_c = sorted(set(int(v) for v in labels.ravel()))
        prime_data.append((p, d2, d3, labels, unique_c))
    print(f"   prime data built", flush=True)

    rng = np.random.default_rng(seed=20260523)
    X_samples = np.zeros(N_SAMPLES, dtype=np.int64)
    t1 = time.time()
    for i in range(N_SAMPLES):
        uncov = np.ones((L, L), dtype=bool)
        uncov[0, :] = False
        uncov[:, 0] = False
        for (p, d2, d3, labels, unique_c) in prime_data:
            c_rand = unique_c[int(rng.choice(len(unique_c)))]
            # Compute mask on the fly
            block = (labels == c_rand)
            k_mod = np.arange(L) % d2
            l_mod = np.arange(L) % d3
            mask = block[k_mod[:, None], l_mod[None, :]]
            uncov &= ~mask
        X_samples[i] = int(uncov.sum())
        if (i + 1) % 10 == 0:
            print(f"   sample {i+1}/{N_SAMPLES}: X = {X_samples[i]}, "
                  f"mean = {X_samples[:i+1].mean():.1f}, "
                  f"min = {X_samples[:i+1].min()}, "
                  f"std = {X_samples[:i+1].std():.1f}  "
                  f"({time.time()-t1:.1f}s)", flush=True)

    interior_n = (L - 1) ** 2
    mu = float(X_samples.mean())
    var = float(X_samples.var())
    sd = float(X_samples.std())
    deviations = X_samples - mu
    mom4 = float((deviations ** 4).mean())
    mom3 = float((deviations ** 3).mean())
    kurtosis_excess = mom4 / var**2 - 3 if var > 0 else 0
    skewness = mom3 / var**1.5 if var > 0 else 0

    cheb_upper = var / mu**2 if mu > 0 else 1.0
    mom4_upper = mom4 / mu**4 if mu > 0 else 1.0
    sigma_norm = mu / sd if sd > 0 else 0
    log_gaussian_upper = -sigma_norm**2 / 2
    log_prod_primes = sum(log(p) for (p, _, _, _, _) in prime_data)

    print()
    print("================ R28b RESULT ================", flush=True)
    print(f"M = {M}, n_samples = {N_SAMPLES}", flush=True)
    print(f"mu = {mu:.2f}, sigma = {sd:.2f}", flush=True)
    print(f"variance = {var:.4e}", flush=True)
    print(f"min X = {X_samples.min()}, max X = {X_samples.max()}", flush=True)
    print(f"skewness = {skewness:.4f}", flush=True)
    print(f"excess kurtosis = {kurtosis_excess:.4f}", flush=True)
    print(f"   sub-Gaussian? {'YES' if kurtosis_excess <= 0 else 'NO'}", flush=True)
    print(f"mu/sigma = {sigma_norm:.4f}", flush=True)
    print(f"Chebyshev upper P[X=0]: {cheb_upper:.4e}", flush=True)
    print(f"4th-moment upper P[X=0]: {mom4_upper:.4e}", flush=True)
    print(f"Gaussian-tail extrapolation log(P[X=0]) <= {log_gaussian_upper:.2f}", flush=True)
    print(f"   in log_10: {log_gaussian_upper / log(10):.2f}", flush=True)
    print(f"log(prod_primes) = {log_prod_primes:.2f}", flush=True)
    print(f"   in log_10: {log_prod_primes / log(10):.2f}", flush=True)
    log_exp_X0 = log_gaussian_upper + log_prod_primes
    print(f"log_10(E[#X=0 classes] under Gaussian): {log_exp_X0 / log(10):.4f}", flush=True)
    if log_exp_X0 < 0:
        print(f">> UNDER SUB-GAUSSIAN: E[#X=0 classes] < 1 — NO m at M={M}", flush=True)
    else:
        print(f">> Even sub-Gaussian doesn't rule out m at M={M}", flush=True)

    out = {
        "M": M, "n_samples": N_SAMPLES,
        "mu": mu, "sigma": sd, "var": var,
        "min_X": int(X_samples.min()), "max_X": int(X_samples.max()),
        "skewness": skewness, "excess_kurtosis": kurtosis_excess,
        "sub_gaussian": kurtosis_excess <= 0,
        "mu_over_sigma": sigma_norm,
        "log_gaussian_upper": log_gaussian_upper,
        "log_prod_primes": log_prod_primes,
        "log_expected_X0_classes_gaussian": log_exp_X0,
        "elapsed_sec": time.time() - t0,
    }
    with open("step3_r28b_result.json", "w") as f:
        json.dump(out, f, indent=2)
    print(f">> Saved (total {time.time()-t0:.1f}s)", flush=True)

if __name__ == "__main__":
    main()
