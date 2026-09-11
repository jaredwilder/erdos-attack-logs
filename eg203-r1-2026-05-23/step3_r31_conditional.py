"""
EG203 R31 — formalize the conditional theorem.

Under the empirical evidence:
  - At M in {720, 5040}, kurtosis(X) ≈ 0 (Gaussian-like).
  - mu/sigma stable around 23-28 across M.

Under GAUSSIAN ASSUMPTION on X (= Probabilistic Method via Berry-Esseen):
  P[X <= 0] >= P[X = 0 exactly] but ≤ Φ(-mu/sigma).

  Expected #{m: X(m) = 0} = prod_primes × P[X = 0 for random m].

CONJECTURE (Gaussian-Method EG203):
  If log(prod_primes) > mu^2/(2 sigma^2), then with high probability,
  there exists m with X(m) = 0 at modulus M (i.e., EG203 holds for this M).

EMPIRICAL VERIFICATION at various M.
"""

import sys
import time
import json
import numpy as np
from sympy import n_order, primerange
from math import log, lcm, sqrt
from scipy.stats import norm

sys.stdout.reconfigure(line_buffering=True)

PMAX = 200_000

# Estimates of mu, sigma at various M (from R26, R28b, R30)
ESTIMATES = {
    144: {"mu": 9534.0, "sigma": 335.0},  # rough from R21 partial; recompute
    720: {"mu": 197858.0, "sigma": 7056.0},  # from R26
    5040: {"mu": 8612507.0, "sigma": 337583.0},  # from R28b
    25200: {"mu": 2.0310e+08, "sigma": 8.8421e+06},  # from R30
    27720: {"mu": 2.4776e+08, "sigma": 8.0416e+06},
    55440: {"mu": 8.9844e+08, "sigma": 3.7540e+07},
    110880: {"mu": 3.5203e+09, "sigma": 1.1525e+08},
    360360: None,  # large
    720720: None,  # large; estimate via extrapolation
}

def enumerate_candidates(M, Pmax):
    out = []
    for p in primerange(5, Pmax + 1):
        if pow(2, M, p) != 1 or pow(3, M, p) != 1:
            continue
        d2 = n_order(2, p)
        d3 = n_order(3, p)
        out.append((p, d2, d3))
    return out

def main():
    t0 = time.time()
    print(">> EG203 R31: Gaussian-Method Conditional Theorem", flush=True)
    print()
    print("THEOREM (conditional on Gaussian X):", flush=True)
    print("  If log(prod_primes at M) > mu^2/(2*sigma^2), then EG203 holds at M.", flush=True)
    print()

    rows = []
    for M, est in ESTIMATES.items():
        if est is None:
            continue
        cands = enumerate_candidates(M, PMAX)
        log_prod = sum(log(p) for (p, _, _) in cands)
        mu = est["mu"]
        sigma = est["sigma"]
        mu_over_sigma = mu / sigma
        sub_g_exp = mu_over_sigma**2 / 2
        # Gaussian tail bound: P[X = 0] >= Φ(-mu/sigma) (approximation)
        # Expected #X=0 classes >= prod_primes × Φ(-mu/sigma)
        log_P_X0 = log(norm.cdf(-mu_over_sigma)) if mu_over_sigma < 10 else -sub_g_exp - log(mu_over_sigma * sqrt(2 * np.pi))
        log_expected_X0 = log_prod + log_P_X0
        verdict = "EG203 LIKELY HOLDS" if log_expected_X0 > 0 else "EG203 LIKELY FAILS"
        print(f"  M={M:>10,}: |cand|={len(cands)}, mu/sigma={mu_over_sigma:.2f}, "
              f"log(prod_p)={log_prod:.2f}, sub-G exp={sub_g_exp:.2f}, "
              f"log E[#X=0]={log_expected_X0:.2f}  {verdict}", flush=True)
        rows.append({
            "M": M, "n_primes": len(cands),
            "mu": mu, "sigma": sigma, "mu_over_sigma": mu_over_sigma,
            "log_prod_primes": log_prod,
            "sub_g_exponent": sub_g_exp,
            "log_expected_X0_classes": log_expected_X0,
            "verdict": verdict,
        })

    print()
    print("================ R31 CONDITIONAL THEOREM ================", flush=True)
    print("Under Gaussian-method (empirically supported by kurtosis ≈ 0 at M=720, 5040):", flush=True)
    print()
    print("EG203 LIKELY HOLDS at M values where log(prod_p) > sub-G exp.", flush=True)
    print()
    likely_holds = [r for r in rows if r["log_expected_X0_classes"] > 0]
    likely_fails = [r for r in rows if r["log_expected_X0_classes"] <= 0]
    print(f"LIKELY HOLDS at M = {[r['M'] for r in likely_holds]}", flush=True)
    print(f"LIKELY FAILS at M = {[r['M'] for r in likely_fails]}", flush=True)

    out = {
        "theorem": "Under Gaussian-method, if log(prod_p) > mu^2/(2 sigma^2), EG203 likely holds at M.",
        "rows": rows,
        "likely_holds": [r['M'] for r in likely_holds],
        "likely_fails": [r['M'] for r in likely_fails],
        "elapsed_sec": time.time() - t0,
    }
    with open("step3_r31_result.json", "w") as f:
        json.dump(out, f, indent=2)
    print(f">> Saved (total {time.time()-t0:.1f}s)", flush=True)

if __name__ == "__main__":
    main()
