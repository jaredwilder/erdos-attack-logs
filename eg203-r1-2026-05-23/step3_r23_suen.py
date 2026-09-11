"""
EG203 R23 — Suen's inequality lower bound on P[X=0].

Suen (1990): For sums of indicators with dependence graph G:
  P[X = 0] >= exp(-mu - Delta * exp(2 * delta_max))
where Delta = sum of pairwise covariances over dependent pairs,
      delta_max = max degree in dependency graph.

For our problem at moderate M, all cells depend on all primes, so dep graph is
COMPLETE. delta_max = N - 1 = huge. Suen with complete graph degenerates to
trivial bound.

Alternative: SUEN-LIKE bounds that use ASSORTATIVE dependency (only cells
sharing the SAME prime share strong dependence).

Empirical Janson-type lower bound:
  P[X = 0] >= max(0, 1 - mu^2 / E[X^2]) — Paley-Zygmund

Compute Paley-Zygmund lower bound numerically.
"""

import sys
import time
import json
import numpy as np
from sympy import n_order, primerange
from math import gcd, lcm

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

def compute_moments_at_M(M, n_pairs_sample=50000):
    cands = enumerate_candidates(M, PMAX)
    L = M
    print(f"   M={M}, |candidates|={len(cands)}", flush=True)

    # Build cell_cosets[K, L, p_idx]
    cell_cosets = np.zeros((L, L, len(cands)), dtype=np.int32)
    lcm_list = []
    for i, (p, d2, d3) in enumerate(cands):
        labels = base_coset_labels(p, d2, d3)
        k_mod = np.arange(L) % d2
        l_mod = np.arange(L) % d3
        cell_cosets[:, :, i] = labels[k_mod[:, None], l_mod[None, :]]
        lcm_list.append(lcm(d2, d3))

    p_uncov = float(np.prod([1.0 - 1.0/L_ for L_ in lcm_list]))
    interior_n = (L - 1) ** 2
    mu = interior_n * p_uncov

    # Sample pairs to estimate E[X^2]
    rng = np.random.default_rng(seed=20260523)
    K1 = rng.integers(1, L, size=n_pairs_sample, dtype=np.int64)
    L1_ = rng.integers(1, L, size=n_pairs_sample, dtype=np.int64)
    K2 = rng.integers(1, L, size=n_pairs_sample, dtype=np.int64)
    L2_ = rng.integers(1, L, size=n_pairs_sample, dtype=np.int64)

    log_p_both = np.zeros(n_pairs_sample, dtype=np.float64)
    for i in range(len(cands)):
        L_lcm = lcm_list[i]
        c1 = cell_cosets[K1, L1_, i]
        c2 = cell_cosets[K2, L2_, i]
        same = (c1 == c2)
        if L_lcm >= 2:
            same_p = 1.0 - 1.0 / L_lcm
            diff_p = 1.0 - 2.0 / L_lcm
            if diff_p > 0:
                log_p_both += np.where(same, np.log(same_p), np.log(diff_p))
            else:
                log_p_both += np.where(same, np.log(max(same_p, 1e-300)), -np.inf)
    p_both = np.exp(log_p_both)
    avg_p_both = float(np.mean(p_both))
    EX2 = interior_n * p_uncov + interior_n * (interior_n - 1) * avg_p_both
    Var = EX2 - mu**2
    return {
        "M": M, "n_primes": len(cands),
        "p_uncov_single": p_uncov,
        "mu": float(mu),
        "EX2": float(EX2),
        "Var": float(Var),
        "interior_n": interior_n,
    }

def paley_zygmund_lower(mu, EX2):
    """P[X > 0] >= mu^2 / E[X^2]. So P[X = 0] <= 1 - mu^2/E[X^2].
    This gives UPPER on P[X=0], not lower. Reverse PZ for X = 0:
    P[X = 0] = 1 - P[X > 0]. PZ gives lower on P[X>0], so UPPER on P[X=0].
    P[X = 0] <= 1 - mu^2/E[X^2]
    """
    return 1.0 - (mu**2 / EX2 if EX2 > 0 else 0)

def chebyshev_upper_on_X_eq_0(mu, Var):
    """P[X = 0] <= P[|X - mu| >= mu] <= Var / mu^2 (Chebyshev)."""
    return Var / mu**2 if mu > 0 else 1.0

def main():
    t0 = time.time()
    print(">> EG203 R23: Suen-style + Paley-Zygmund + Chebyshev bounds", flush=True)
    rows = []
    for M in [144, 720, 5040, 25200, 360360]:
        print(f"\n>> M = {M}", flush=True)
        moments = compute_moments_at_M(M)
        mu = moments["mu"]
        Var = moments["Var"]
        EX2 = moments["EX2"]
        pz_upper = paley_zygmund_lower(mu, EX2)
        cheb_upper = chebyshev_upper_on_X_eq_0(mu, Var)
        print(f"   mu = {mu:.2f}", flush=True)
        print(f"   Var = {Var:.2f}", flush=True)
        print(f"   E[X^2] = {EX2:.2f}", flush=True)
        print(f"   Paley-Zygmund: P[X=0] <= 1 - mu^2/E[X^2] = {pz_upper:.6f}", flush=True)
        print(f"   Chebyshev: P[X=0] <= Var/mu^2 = {cheb_upper:.6f}", flush=True)
        moments["paley_zygmund_upper"] = pz_upper
        moments["chebyshev_upper"] = cheb_upper
        rows.append(moments)

    print()
    print("================ R23 SUMMARY ================", flush=True)
    print(f"{'M':>10} {'|primes|':>10} {'mu':>14} {'Var':>14} {'PZ_upper':>12} {'Cheb_upper':>12}", flush=True)
    for r in rows:
        print(f"{r['M']:>10,} {r['n_primes']:>10} {r['mu']:>14.2f} {r['Var']:>14.2f} "
              f"{r['paley_zygmund_upper']:>12.6f} {r['chebyshev_upper']:>12.6f}", flush=True)

    print()
    print(">> Both Paley-Zygmund and Chebyshev give the SAME quantitative bound:", flush=True)
    print("   P[X = 0] <= Var/mu^2.", flush=True)
    print(">> Note this is an UPPER bound. For a LOWER bound > 0 we'd need a different approach", flush=True)
    print("   (Suen, Lovász, or constructive existence).", flush=True)
    print(">> The PZ/Cheb upper bound at moderate M is:", flush=True)
    for r in rows:
        print(f"     M={r['M']}: P[X=0] <= {r['chebyshev_upper']:.4f}", flush=True)

    out = {"rows": rows, "elapsed_sec": time.time() - t0}
    with open("step3_r23_result.json", "w") as f:
        json.dump(out, f, indent=2)
    print(f">> Saved (total {time.time()-t0:.1f}s)", flush=True)

if __name__ == "__main__":
    main()
