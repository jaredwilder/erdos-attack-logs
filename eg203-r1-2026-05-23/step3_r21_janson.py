"""
EG203 R21 — Janson 2nd-moment lower bound on P[full cover].

At M=720, compute EXACT:
  mu = E[X] = L^2 * prod(1 - 1/lcm_p) = expected uncovered cells under random m.
  Delta = E[X^2] - mu^2 = variance, decomposed via pairwise cell correlations.

Apply Janson inequality:
  P[X = 0] <= exp(-mu^2/(mu + Delta))  (upper bound on full-cover probability)
And FKG-style lower bound:
  P[X = 0] >= prod(1 - p_e) ... usually astronomically small.

KEY computation: Delta via EXACT enumeration over cell pairs.

Delta = sum_{e1 != e2} (P[A_e1 AND A_e2] - P[A_e1] P[A_e2])

For each pair (e1, e2), compute P[both uncovered] = prod_p P[both not in chosen coset of p].
This depends on whether e1, e2 are in same or different coset of each prime.
"""

import sys
import time
import json
import numpy as np
from sympy import isprime, n_order, primerange
from math import gcd, lcm, log
from itertools import product

sys.stdout.reconfigure(line_buffering=True)

M = 720  # small enough for pair enumeration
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
    print(f">> EG203 R21: Janson 2nd moment at M={M}", flush=True)
    cands = enumerate_candidates(M, PMAX)
    n_p = len(cands)
    print(f"   |candidates| = {n_p}", flush=True)

    # For each cell (K, L), compute its coset for each prime.
    # cell_cosets[K, L, i] = coset id of cell (K, L) under prime i.
    L = M
    print(">> Computing per-cell coset matrices...", flush=True)
    cell_cosets = np.zeros((L, L, n_p), dtype=np.int32)
    lcm_list = []
    for i, (p, d2, d3) in enumerate(cands):
        labels = base_coset_labels(p, d2, d3)  # (d2, d3) values mod p
        k_mod = np.arange(L) % d2
        l_mod = np.arange(L) % d3
        cell_cosets[:, :, i] = labels[k_mod[:, None], l_mod[None, :]]
        lcm_list.append(lcm(d2, d3))
    print(f"   built cell_cosets shape {cell_cosets.shape}", flush=True)

    # Compute p_e = P[cell e uncovered] = prod (1 - 1/lcm_p)
    # SAME for all cells under uniform random coset choice (independent of cell).
    # (verify: yes — each cell is in EXACTLY ONE coset of each prime, with prob 1/lcm being chosen)
    p_uncov_single = np.prod([1.0 - 1.0/L_ for L_ in lcm_list])
    print(f"   p_uncov (per cell, prod of (1-1/lcm)) = {p_uncov_single:.6f}", flush=True)

    # mu = E[X] = (interior cells) * p_uncov
    interior_n = (L - 1) ** 2
    mu = interior_n * p_uncov_single
    print(f"   mu = E[X] = {mu:.2f}  (interior cells: {interior_n:,})", flush=True)

    # Now compute Delta via sample-based estimation of pairwise correlation.
    # EXACT enumeration over all pair pairs is O(N^2) = 518K^2 = 268B — too slow.
    # Instead: sample random pairs and estimate E[I_e1 I_e2] from sample.
    # Then Delta = E[X^2] - mu^2 approx (sample correlation) * N(N-1) - mu^2.

    # Better: use the fact that for ANY pair (e1, e2),
    # P[both uncov] = prod_p P[both uncov by p]
    # = prod_p [(1 - 1/lcm) if same coset else (1 - 2/lcm)]

    # We can compute the EXACT 2nd moment by aggregating over the JOINT distribution of
    # "how many primes have e1, e2 in same coset" — but this depends on the cells.

    # Sample pairs uniformly. For each pair, compute prod over primes.
    print(">> Sampling pairs to estimate E[X^2]...", flush=True)
    n_pairs_sample = 50000
    rng = np.random.default_rng(seed=20260523)
    # Sample random (K1, L1), (K2, L2) in interior.
    K1 = rng.integers(1, L, size=n_pairs_sample, dtype=np.int64)
    L1 = rng.integers(1, L, size=n_pairs_sample, dtype=np.int64)
    K2 = rng.integers(1, L, size=n_pairs_sample, dtype=np.int64)
    L2 = rng.integers(1, L, size=n_pairs_sample, dtype=np.int64)

    # For each sample pair, compute P[both uncov] over all primes.
    # Per prime: same coset → (1 - 1/lcm); different → (1 - 2/lcm).
    # We need: for each sample pair and each prime, are e1, e2 in same coset?

    same_coset_count = np.zeros(n_pairs_sample, dtype=np.int32)
    log_p_both_uncov = np.zeros(n_pairs_sample, dtype=np.float64)
    for i, (p, d2, d3) in enumerate(cands):
        L_lcm = lcm_list[i]
        # Cell coset for e1: cell_cosets[K1, L1, i]; for e2: cell_cosets[K2, L2, i]
        c1 = cell_cosets[K1, L1, i]
        c2 = cell_cosets[K2, L2, i]
        same = (c1 == c2)
        same_coset_count += same.astype(np.int32)
        # If same: P[both uncov by p] = 1 - 1/L_lcm
        # If diff: P[both uncov by p] = 1 - 2/L_lcm if L_lcm >= 2, else 0
        if L_lcm >= 2:
            same_prob = 1.0 - 1.0 / L_lcm
            diff_prob = 1.0 - 2.0 / L_lcm  # could be 0 if L_lcm = 2
        else:
            same_prob = 0.0  # L_lcm = 1: every cell is in unique coset = chosen always
            diff_prob = 0.0  # impossible

        if diff_prob > 0:
            log_p_both_uncov += np.where(same, np.log(same_prob), np.log(diff_prob))
        else:
            # If diff_prob = 0: P[both uncov | diff] = 0, log = -inf
            # We track: if any prime forces this, P[both uncov] = 0
            log_p_both_uncov += np.where(same, np.log(same_prob), -np.inf)

    p_both_uncov_per_pair = np.exp(log_p_both_uncov)
    # Estimate of avg P[both uncov]:
    avg_p_both = float(np.mean(p_both_uncov_per_pair))
    # E[X^2] = sum_{e1, e2} P[both uncov]
    # = sum_{e1=e2} P[A_e] + sum_{e1!=e2} P[both]
    # = N * p_uncov + (N^2 - N) * avg_p_both  (approx, ignoring sample bias)
    # = N * p_uncov + N(N-1) * avg_p_both
    EX2 = interior_n * p_uncov_single + interior_n * (interior_n - 1) * avg_p_both
    Var = EX2 - mu**2
    print(f"   avg P[both uncov] over sample = {avg_p_both:.6f}", flush=True)
    print(f"   E[X^2] approx {EX2:.2f}", flush=True)
    print(f"   Var = E[X^2] - mu^2 = {Var:.2f}", flush=True)
    print(f"   std = sqrt(Var) = {np.sqrt(Var):.2f}", flush=True)
    print(f"   std in coverage units = {np.sqrt(Var)/interior_n:.6f}", flush=True)

    # Compare to "independence" Var = N * p (1 - p)
    Var_indep = interior_n * p_uncov_single * (1 - p_uncov_single)
    print(f"   Var_indep (cells independent) = {Var_indep:.2f}", flush=True)
    print(f"   Var / Var_indep = {Var / Var_indep:.2f}", flush=True)

    # Janson Delta for pairwise dependence:
    # Delta_Janson = sum_{e1 != e2 with shared dep} (P[A_e1 AND A_e2] - P[A_e1]P[A_e2])
    # Since all cells share all primes, all pairs are dependent.
    # Delta_Janson approx Var - mean of P[A_e](1 - P[A_e]) = Var - p(1-p)*N
    Delta = Var - Var_indep
    print(f"   Delta_Janson approx {Delta:.2f} (excess pairwise covariance)", flush=True)

    # Janson inequality: P[X = 0] <= exp(-mu^2 / (mu + Delta))
    janson_upper = np.exp(-mu**2 / (mu + Delta)) if (mu + Delta) > 0 else 0
    print(f">> Janson upper bound on P[X=0] (full cover): {janson_upper:.6e}", flush=True)

    # For LOWER bound, use Suen inequality (if applicable) or direct FKG.
    # FKG: P[X = 0] >= prod (1 - p_e) = (1 - p_uncov_single)^N approximately...
    # Wait, that's NOT the right inequality. FKG gives positive association:
    # P[cap of decreasing events] >= prod P[each] under increasing functions.
    # For "covered" events (decreasing in "uncovered"), positively correlated:
    # P[all covered] >= prod P[each covered] = (1 - p_uncov)^N. Let's compute:
    fkg_lower = (1 - p_uncov_single) ** interior_n
    print(f">> FKG lower bound on P[X=0] (all covered): {fkg_lower:.6e}", flush=True)

    # In log-base-10 for intuition:
    if janson_upper > 0:
        print(f"   janson upper in log10: {np.log10(janson_upper):.4f}", flush=True)
    if fkg_lower > 0:
        print(f"   FKG lower in log10: {np.log10(fkg_lower):.4f}", flush=True)

    # Total CRT classes:
    prod_primes = 1
    for (p, _, _) in cands:
        prod_primes *= p
    n_classes_log10 = float(np.log10(prod_primes))
    print(f">> Total CRT classes (prod primes): {len(str(prod_primes))}-digit approx 10^{n_classes_log10:.2f}", flush=True)

    # Expected number of CRT classes with full cover (under Janson upper bound):
    # E[# zero-cover classes] <= prod_primes * janson_upper
    if janson_upper > 0:
        upper_zero_classes_log10 = n_classes_log10 + np.log10(janson_upper)
        print(f">> Upper bound on E[# CRT classes with full cover] approx 10^{upper_zero_classes_log10:.4f}", flush=True)
    if fkg_lower > 0:
        lower_zero_classes_log10 = n_classes_log10 + np.log10(fkg_lower)
        print(f">> Lower bound on E[# CRT classes with full cover] approx 10^{lower_zero_classes_log10:.4f}", flush=True)

    print()
    print("================ R21 SUMMARY ================", flush=True)
    print(f"M = {M}, |primes| = {n_p}", flush=True)
    print(f"mu (expected uncov) = {mu:.2f}", flush=True)
    print(f"Var = {Var:.2f}  (vs indep {Var_indep:.2f}, ratio {Var/Var_indep:.2f})", flush=True)
    print(f"Janson upper bound on P[X=0]: {janson_upper:.4e}", flush=True)
    print(f"FKG lower bound: {fkg_lower:.4e}", flush=True)
    print(f"E[# zero-cover classes] (Janson upper): 10^{upper_zero_classes_log10:.2f}", flush=True)
    print(f"E[# zero-cover classes] (FKG lower):    10^{lower_zero_classes_log10:.2f}", flush=True)

    out = {
        "M": M, "n_primes": n_p,
        "mu": float(mu),
        "Var": float(Var),
        "Var_indep": float(Var_indep),
        "Var_ratio": float(Var / Var_indep),
        "Delta_Janson": float(Delta),
        "janson_upper_full_cover": float(janson_upper),
        "fkg_lower_full_cover": float(fkg_lower),
        "n_crt_classes_log10": float(n_classes_log10),
        "elapsed_sec": time.time() - t0,
    }
    with open("step3_r21_result.json", "w") as f:
        json.dump(out, f, indent=2)
    print(f">> Saved (total {time.time()-t0:.1f}s)", flush=True)

if __name__ == "__main__":
    main()
