"""
EG203 R33 — ANALYTICAL scan of mu/sigma at many M values.

Compute mu, sigma EXACTLY (no sampling) using pair correlations:
  mu = L^2 * prod (1 - 1/lcm_p)
  Var = sum_pair (P[both uncov] - P[uncov]^2)

This requires summing over cell pairs. For tractability, use sample pairs.

Find ALL M (within M sequence) where log(prod_p) > mu^2/(2 sigma^2).
These are candidate M for EG203 positive resolution.
"""

import sys
import time
import json
import numpy as np
from sympy import n_order, primerange
from math import lcm, log, sqrt

sys.stdout.reconfigure(line_buffering=True)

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

def estimate_var(M, cands, n_pair_sample=50000, rng_seed=20260523):
    """Estimate Var(X) via random pair sampling."""
    L = M
    rng = np.random.default_rng(seed=rng_seed)
    interior = (L - 1) ** 2
    K1 = rng.integers(1, L, size=n_pair_sample, dtype=np.int64)
    L1 = rng.integers(1, L, size=n_pair_sample, dtype=np.int64)
    K2 = rng.integers(1, L, size=n_pair_sample, dtype=np.int64)
    L2_ = rng.integers(1, L, size=n_pair_sample, dtype=np.int64)
    log_p_both = np.zeros(n_pair_sample, dtype=np.float64)
    for (p, d2, d3) in cands:
        L_lcm = lcm(d2, d3)
        labels = base_coset_labels(p, d2, d3)
        c1 = labels[K1 % d2, L1 % d3]
        c2 = labels[K2 % d2, L2_ % d3]
        same = (c1 == c2)
        if L_lcm >= 2:
            same_p = 1.0 - 1.0/L_lcm
            diff_p = 1.0 - 2.0/L_lcm
            if diff_p > 0:
                log_p_both += np.where(same, np.log(same_p), np.log(diff_p))
            else:
                log_p_both += np.where(same, np.log(max(same_p, 1e-300)), -np.inf)
    p_both = np.exp(log_p_both)
    avg_p_both = float(np.mean(p_both))
    p_uncov_single = 1.0
    for (p, d2, d3) in cands:
        p_uncov_single *= (1 - 1/lcm(d2, d3))
    mu = interior * p_uncov_single
    EX2 = interior * p_uncov_single + interior * (interior - 1) * avg_p_both
    Var = EX2 - mu**2
    return mu, Var, p_uncov_single

def main():
    t0 = time.time()
    print(">> EG203 R33: analytical scan of mu/sigma", flush=True)

    M_LIST = [
        144, 360, 504, 720, 840, 1260, 2520, 5040, 7560, 9240, 12600, 16800,
        25200, 27720, 30240, 50400, 55440, 75600, 110880, 138600
    ]

    rows = []
    for M in M_LIST:
        t1 = time.time()
        cands = enumerate_candidates(M, PMAX)
        if not cands:
            continue
        mu, Var, p_uncov = estimate_var(M, cands)
        if Var <= 0:
            continue
        sigma = sqrt(Var)
        mu_over_sigma = mu / sigma
        log_prod = sum(log(p) for (p, _, _) in cands)
        sub_g_exp = mu_over_sigma**2 / 2
        log_expected = log_prod - sub_g_exp
        verdict = "PERMITS" if log_expected > 0 else "REJECTS"
        elapsed = time.time() - t1
        print(f"   M={M:>10,}: |cand|={len(cands):>3}, mu/sig={mu_over_sigma:6.2f}, "
              f"log(prod_p)={log_prod:7.2f}, sub-G={sub_g_exp:7.2f}, "
              f"log E[#X=0]={log_expected:7.2f}  {verdict}  ({elapsed:.1f}s)", flush=True)
        rows.append({
            "M": M, "n_primes": len(cands),
            "mu": mu, "sigma": sigma, "mu_over_sigma": mu_over_sigma,
            "log_prod_primes": log_prod, "sub_g_exp": sub_g_exp,
            "log_expected_X0": log_expected, "verdict": verdict,
        })

    permits = [r for r in rows if r["verdict"] == "PERMITS"]
    print()
    print("================ R33 SUMMARY ================", flush=True)
    print(f"sub-G PERMITS at M values: {[r['M'] for r in permits]}", flush=True)
    print()
    if permits:
        smallest_permit = min(r["M"] for r in permits)
        print(f">> SMALLEST M where sub-G predicts EG203 positive resolution: {smallest_permit}", flush=True)
        relevant = [r for r in permits if r["M"] == smallest_permit][0]
        print(f">>   log E[#X=0 classes] at M={smallest_permit}: {relevant['log_expected_X0']:.4f}", flush=True)
        print(f">>   = approximately {int(np.exp(relevant['log_expected_X0']))} valid m's predicted to exist", flush=True)

    out = {"rows": rows, "permits_M_list": [r['M'] for r in permits],
           "elapsed_sec": time.time() - t0}
    with open("step3_r33_result.json", "w") as f:
        json.dump(out, f, indent=2)
    print(f">> Saved (total {time.time()-t0:.1f}s)", flush=True)

if __name__ == "__main__":
    main()
