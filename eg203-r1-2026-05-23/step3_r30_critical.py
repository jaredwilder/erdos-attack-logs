"""
EG203 R30 — find critical M where sub-G transitions for EG203.

At each M, sample 30 m's, compute mu/sigma, compute critical threshold,
compare to log(prod_primes). Find smallest M where sub-G permits existence.

For larger M (memory): use sample-based estimation (sample cells, not full torus).
"""

import sys
import time
import json
import numpy as np
from sympy import n_order, primerange
from math import gcd, lcm, log

sys.stdout.reconfigure(line_buffering=True)

PMAX = 200_000
N_SAMPLES = 30
CELL_SAMPLE_N = 500_000  # sample-based for large M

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

def sample_X_at_M(M, cands, n_samples, rng):
    """Estimate X mean and std via cell-sampling at M."""
    Ks = rng.integers(1, M, size=CELL_SAMPLE_N, dtype=np.int64)
    Ls = rng.integers(1, M, size=CELL_SAMPLE_N, dtype=np.int64)
    # Precompute per-prime sample labels
    sample_labels = []
    for (p, d2, d3) in cands:
        pow2 = np.array([pow(2, int(k), p) for k in range(d2)], dtype=np.int64)
        pow3 = np.array([pow(3, int(l), p) for l in range(d3)], dtype=np.int64)
        labels = (pow2[Ks % d2] * pow3[Ls % d3]) % p
        sample_labels.append((p, d2, d3, labels.astype(np.int32)))
    # Get unique cosets per prime
    cosets_per_prime = []
    for (p, d2, d3, _) in sample_labels:
        full_labels = base_coset_labels(p, d2, d3)
        unique_c = sorted(set(int(v) for v in full_labels.ravel()))
        cosets_per_prime.append(unique_c)
    # Sample X: for each sample, random coset assignment, count uncov cells (in sample).
    X_estimates = []
    for s in range(n_samples):
        is_uncov = np.ones(CELL_SAMPLE_N, dtype=bool)
        for ((p, d2, d3, labels), unique_c) in zip(sample_labels, cosets_per_prime):
            c_chosen = unique_c[int(rng.choice(len(unique_c)))]
            is_uncov &= (labels != c_chosen)
        n_uncov_sample = int(is_uncov.sum())
        # Scale up
        interior_n = (M - 1) ** 2
        X_est = n_uncov_sample * interior_n / CELL_SAMPLE_N
        X_estimates.append(X_est)
    return np.array(X_estimates)

def main():
    t0 = time.time()
    print(">> EG203 R30: critical M mapping (sub-G transition)", flush=True)
    M_LIST = [5040, 25200, 27720, 55440, 110880, 360360, 720720]
    rng = np.random.default_rng(seed=20260523)
    rows = []
    for M in M_LIST:
        t1 = time.time()
        cands = enumerate_candidates(M, PMAX)
        log_prod = sum(log(p) for (p, _, _) in cands)
        S = sum(1.0 / lcm(d2, d3) for (p, d2, d3) in cands)
        if M <= 7000:
            # Use full torus approach (R28b style)
            pass  # placeholder, use sample approach for consistency
        X_est = sample_X_at_M(M, cands, N_SAMPLES, rng)
        mu = float(X_est.mean())
        sigma = float(X_est.std())
        if sigma > 0:
            mu_over_sigma = mu / sigma
            sub_g_exp = mu_over_sigma**2 / 2
            log_expected_X0 = -sub_g_exp + log_prod
            permits = log_expected_X0 >= 0
        else:
            mu_over_sigma = 0
            sub_g_exp = 0
            log_expected_X0 = log_prod
            permits = True
        elapsed = time.time() - t1
        print(f"   M={M:>10,}: |cand|={len(cands):>3}, S={S:.4f}, "
              f"mu={mu:.4e}, sigma={sigma:.4e}, mu/sigma={mu_over_sigma:.2f}, "
              f"log(prod_p)={log_prod:.2f}, sub-G exp={sub_g_exp:.2f}, "
              f"E[#X=0]: {'PERMITS (log='+str(round(log_expected_X0,2))+')' if permits else 'REJECTS (log='+str(round(log_expected_X0,2))+')'}  "
              f"({elapsed:.1f}s)", flush=True)
        rows.append({
            "M": M, "n_primes": len(cands), "S": S,
            "mu": mu, "sigma": sigma, "mu_over_sigma": mu_over_sigma,
            "log_prod_primes": log_prod, "sub_g_exponent": sub_g_exp,
            "log_expected_X0_subG": log_expected_X0,
            "subG_permits": permits,
        })

    print()
    print("================ R30 SUMMARY ================", flush=True)
    print(f"{'M':>10} {'|cand|':>8} {'mu/sigma':>10} {'log(prod_p)':>12} {'sub-G_exp':>10} {'verdict':>15}", flush=True)
    for r in rows:
        verdict = "PERMITS" if r["subG_permits"] else "REJECTS"
        print(f"{r['M']:>10,} {r['n_primes']:>8} {r['mu_over_sigma']:>10.2f} "
              f"{r['log_prod_primes']:>12.2f} {r['sub_g_exponent']:>10.2f} {verdict:>15}", flush=True)

    # Find critical M
    print()
    transitions = []
    for i in range(len(rows) - 1):
        if rows[i]["subG_permits"] != rows[i+1]["subG_permits"]:
            transitions.append((rows[i]["M"], rows[i+1]["M"]))
    if transitions:
        print(f">> sub-G transition between M values: {transitions}", flush=True)
    else:
        print(f">> No transition observed in this M range", flush=True)

    out = {"rows": rows, "elapsed_sec": time.time() - t0}
    with open("step3_r30_result.json", "w") as f:
        json.dump(out, f, indent=2)
    print(f">> Saved (total {time.time()-t0:.1f}s)", flush=True)

if __name__ == "__main__":
    main()
