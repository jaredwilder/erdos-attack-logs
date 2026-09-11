"""
EG203 R32 — full-torus sample verification at M=25200.

50 samples at M=25200, full torus eval. Compute mu, sigma, kurtosis, min.
Compare empirical min to sub-G prediction.
"""

import sys
import time
import json
import numpy as np
from sympy import n_order, primerange
from math import lcm, log, sqrt

sys.stdout.reconfigure(line_buffering=True)

M = 25200
PMAX = 200_000
N_SAMPLES = 50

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
    print(f">> EG203 R32: full-torus verify at M={M}", flush=True)
    cands = enumerate_candidates(M, PMAX)
    L = M
    print(f"   |candidates| = {len(cands)}", flush=True)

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
            block = (labels == c_rand)
            k_mod = np.arange(L) % d2
            l_mod = np.arange(L) % d3
            mask = block[k_mod[:, None], l_mod[None, :]]
            uncov &= ~mask
        X_samples[i] = int(uncov.sum())
        if (i + 1) % 5 == 0:
            cur = X_samples[:i+1]
            print(f"   sample {i+1}/{N_SAMPLES}: X={X_samples[i]}, "
                  f"mean={cur.mean():.1f}, std={cur.std():.1f}, min={cur.min()}, max={cur.max()}  "
                  f"({time.time()-t1:.1f}s)", flush=True)

    mu = float(X_samples.mean())
    sd = float(X_samples.std())
    interior = (L - 1) ** 2
    devs = X_samples - mu
    mom4 = float((devs**4).mean())
    skew = float((devs**3).mean()) / sd**3 if sd > 0 else 0
    kurt = mom4 / sd**4 - 3 if sd > 0 else 0
    mu_over_sigma = mu / sd
    log_prod_primes = sum(log(p) for (p, _, _, _, _) in prime_data)
    sub_g_exp = mu_over_sigma**2 / 2
    log_expected_X0 = log_prod_primes - sub_g_exp

    # Predicted min X over all CRT classes under sub-G
    pred_min_X = mu - sd * sqrt(2 * log_prod_primes)

    print()
    print("================ R32 RESULT ================", flush=True)
    print(f"M = {M}, full torus, N = {N_SAMPLES}", flush=True)
    print(f"mu = {mu:.2f}, sigma = {sd:.2f}", flush=True)
    print(f"mu/sigma = {mu_over_sigma:.4f}", flush=True)
    print(f"skewness = {skew:.4f}", flush=True)
    print(f"excess kurtosis = {kurt:.4f}  (sub-Gaussian if <= 0)", flush=True)
    print(f"empirical min X = {X_samples.min()} ({X_samples.min()/interior:.6f})", flush=True)
    print(f"sub-G predicted min X over all CRT classes = {pred_min_X:.0f}", flush=True)
    print(f"   in coverage units: {pred_min_X / interior:.6f}", flush=True)
    if pred_min_X <= 0:
        print(f">> sub-G predicts EG203 HOLDS at M={M} (min X can reach 0)", flush=True)
    else:
        print(f">> sub-G predicts EG203 FAILS at M={M} (min X >= {pred_min_X:.0f} > 0)", flush=True)
    print()
    print(f"log_prod_primes = {log_prod_primes:.2f}", flush=True)
    print(f"sub-G exponent = {sub_g_exp:.2f}", flush=True)
    print(f"log E[#X=0 classes] = {log_expected_X0:.4f}", flush=True)
    if log_expected_X0 > 0:
        print(f">> CONFIRMED: log E[#X=0] > 0, EG203 LIKELY HOLDS at M={M}", flush=True)
    else:
        print(f">> log E[#X=0] < 0, EG203 LIKELY FAILS", flush=True)

    out = {
        "M": M, "n_samples": N_SAMPLES,
        "mu": mu, "sigma": sd, "min_X": int(X_samples.min()),
        "skewness": skew, "excess_kurtosis": kurt,
        "mu_over_sigma": mu_over_sigma,
        "log_prod_primes": log_prod_primes,
        "sub_g_exponent": sub_g_exp,
        "log_expected_X0": log_expected_X0,
        "predicted_min_X_subG": pred_min_X,
        "subG_predicts_existence": pred_min_X <= 0,
        "elapsed_sec": time.time() - t0,
    }
    with open("step3_r32_result.json", "w") as f:
        json.dump(out, f, indent=2)
    print(f">> Saved (total {time.time()-t0:.1f}s)", flush=True)

if __name__ == "__main__":
    main()
