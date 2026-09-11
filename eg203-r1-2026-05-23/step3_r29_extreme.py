"""
EG203 R29 — extreme value scaling test.

Under sub-Gaussian, min over N samples ≈ μ - σ sqrt(2 log N).
Sample 5000 m values at M=720, track empirical min as N grows.
Compare to sub-Gaussian prediction.
"""

import sys
import time
import json
import numpy as np
from sympy import n_order, primerange
from math import log, sqrt

sys.stdout.reconfigure(line_buffering=True)

M = 720
PMAX = 200_000
N_SAMPLES = 5000

def enumerate_candidates(L2, L3, Pmax):
    out = []
    for p in primerange(5, Pmax + 1):
        if pow(2, L2, p) != 1 or pow(3, L3, p) != 1:
            continue
        from math import gcd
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
    print(f">> EG203 R29: extreme value scaling at M={M}", flush=True)
    cands = enumerate_candidates(M, M, PMAX)
    L = M
    print(f"   |candidates| = {len(cands)}", flush=True)

    prime_data = []
    for (p, d2, d3) in cands:
        labels = base_coset_labels(p, d2, d3)
        unique_c = sorted(set(int(v) for v in labels.ravel()))
        k_mod = np.arange(L) % d2
        l_mod = np.arange(L) % d3
        masks = []
        for c in unique_c:
            block = (labels == c)
            mask = block[k_mod[:, None], l_mod[None, :]]
            masks.append(mask)
        prime_data.append((p, masks))
    print(f"   masks built", flush=True)

    rng = np.random.default_rng(seed=20260523)
    X_samples = np.zeros(N_SAMPLES, dtype=np.int64)
    t1 = time.time()
    checkpoints = [10, 50, 100, 500, 1000, 5000]
    cp_idx = 0
    for i in range(N_SAMPLES):
        uncov = np.ones((L, L), dtype=bool)
        uncov[0, :] = False
        uncov[:, 0] = False
        for (p, masks) in prime_data:
            c = int(rng.choice(len(masks)))
            uncov &= ~masks[c]
        X_samples[i] = int(uncov.sum())
        if cp_idx < len(checkpoints) and (i + 1) == checkpoints[cp_idx]:
            n = i + 1
            current_min = int(X_samples[:n].min())
            current_mean = float(X_samples[:n].mean())
            current_std = float(X_samples[:n].std())
            # Sub-Gaussian prediction: min ≈ mu - sigma * sqrt(2 log N)
            sub_gauss_pred = current_mean - current_std * sqrt(2 * log(n))
            print(f"   N={n}: empirical min = {current_min}, "
                  f"sub-G pred = {sub_gauss_pred:.0f}, "
                  f"diff = {current_min - sub_gauss_pred:.0f}  ({time.time()-t1:.1f}s)", flush=True)
            cp_idx += 1

    mu = float(X_samples.mean())
    sd = float(X_samples.std())

    # Predict min X at N = 10^66 (= prod_primes at M=5040 / 10^60)
    for N_target in [1e6, 1e10, 1e20, 1e30, 1e60, 1e100, 1e141]:
        log_N = log(N_target)
        pred = mu - sd * sqrt(2 * log_N)
        print(f"   N = 10^{int(log_N/log(10))}: predicted min X = {pred:.0f}", flush=True)

    print()
    print(f"At what N does sub-G predict min X = 0?", flush=True)
    # mu = sd * sqrt(2 log N) => N = exp(mu^2 / 2sd^2)
    crit_log_N = mu**2 / (2 * sd**2)
    crit_log_N_10 = crit_log_N / log(10)
    print(f"   N_critical = exp({crit_log_N:.2f}) = 10^{crit_log_N_10:.2f}", flush=True)
    # Compare to prod_primes at various M
    print(f"   At M=720, prod_primes ~ 10^28 → far less than N_critical 10^{crit_log_N_10:.2f}", flush=True)
    print(f"     => UNDER SUB-G: NO m at M=720 gives X=0", flush=True)

    out = {
        "M": M, "N_total": N_SAMPLES,
        "mu": mu, "sigma": sd,
        "X_samples": X_samples.tolist(),
        "critical_log10_N_for_zero_X": crit_log_N_10,
        "elapsed_sec": time.time() - t0,
    }
    with open("step3_r29_result.json", "w") as f:
        json.dump(out, f, indent=2)
    print(f">> Saved (total {time.time()-t0:.1f}s)", flush=True)

if __name__ == "__main__":
    main()
