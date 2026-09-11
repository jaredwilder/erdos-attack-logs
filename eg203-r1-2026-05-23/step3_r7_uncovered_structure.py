"""
EG203 R7 — structural analysis of uncovered cells at M=5040.

Tests:
  A. Marginal distributions (rows K, cols L, diagonals).
  B. 2D DFT magnitude — look for spectral peaks indicating algebraic structure.
  C. Subgroup test: does the uncovered set look like a coset of a subgroup of Z/5040 x Z/5040?
  D. Single-prime extension test: for each prime q with ord_q(2), ord_q(3) > those in current set,
     check if there's a coset choice of q covering all uncovered cells (or substantial fraction).
  E. Entropy comparison vs random null model.
"""

import sys
import numpy as np
from sympy import isprime, n_order, primerange
from math import gcd, lcm
import json
import time

sys.stdout.reconfigure(line_buffering=True)

L = 5040
PMAX_FOR_CAND = 200000
PMAX_FOR_EXTENSION = 500000  # search bigger primes for the extension test

def enumerate_candidates(M, Pmax):
    out = []
    for p in primerange(5, Pmax + 1):
        if p in (2, 3):
            continue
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

def greedy_cover(L, candidates):
    uncov = np.ones((L, L), dtype=bool)
    uncov[0, :] = False
    uncov[:, 0] = False
    used = set()
    chosen = []
    it = 0
    while uncov.any():
        it += 1
        best = (None, None, 0)
        for (p, d2, d3) in candidates:
            if p in used:
                continue
            assert L % d2 == 0 and L % d3 == 0
            cb = uncov.reshape(L // d2, d2, L // d3, d3).sum(axis=(0, 2))
            labels = base_coset_labels(p, d2, d3)
            scores = np.bincount(labels.ravel(), weights=cb.ravel(), minlength=p)
            c_best = int(np.argmax(scores))
            s = float(scores[c_best])
            if s > best[2]:
                best = (p, c_best, s)
        if best[0] is None or best[2] <= 0:
            break
        p_, c_, s_ = best
        d2_, d3_ = next((d2, d3) for (pp, d2, d3) in candidates if pp == p_)
        labels = base_coset_labels(p_, d2_, d3_)
        block_match = (labels == c_)
        k_mod = np.arange(L) % d2_
        l_mod = np.arange(L) % d3_
        mask = block_match[k_mod[:, None], l_mod[None, :]]
        uncov &= ~mask
        used.add(p_)
        chosen.append({"p": p_, "c": c_, "d2": d2_, "d3": d3_})
        if it > 200:
            break
    return uncov, chosen

def main():
    t0 = time.time()
    print(f">> EG203 R7: structural analysis of uncovered cells at M=L={L}", flush=True)
    candidates = enumerate_candidates(L, PMAX_FOR_CAND)
    print(f"   |candidates| = {len(candidates)}", flush=True)

    print(">> Running greedy to reproduce R5/R6 plateau...", flush=True)
    uncov, chosen = greedy_cover(L, candidates)
    n_uncov = int(uncov.sum())
    interior = (L - 1) * (L - 1)
    print(f"   uncovered = {n_uncov:,} of {interior:,} interior cells "
          f"({n_uncov/interior*100:.2f}%)  (elapsed {time.time()-t0:.1f}s)", flush=True)

    # ============================================================
    # Test A: marginal distributions
    # ============================================================
    print()
    print(">> Test A: marginal distributions", flush=True)
    row_sums = uncov.sum(axis=1)  # per K
    col_sums = uncov.sum(axis=0)  # per L
    # row_sums[K] = number of uncovered cells with first coord K.
    # Expected under uniform: total / L
    expected_per_row = n_uncov / L
    row_chisq = float(((row_sums - expected_per_row) ** 2).sum() / expected_per_row)
    col_chisq = float(((col_sums - expected_per_row) ** 2).sum() / expected_per_row)
    print(f"   row sums: min={int(row_sums.min())} max={int(row_sums.max())} "
          f"mean={float(row_sums.mean()):.1f} std={float(row_sums.std()):.1f}  "
          f"chi-sq vs uniform: {row_chisq:.1f} (df={L-1})", flush=True)
    print(f"   col sums: min={int(col_sums.min())} max={int(col_sums.max())} "
          f"mean={float(col_sums.mean()):.1f} std={float(col_sums.std()):.1f}  "
          f"chi-sq vs uniform: {col_chisq:.1f}", flush=True)
    # Highly non-uniform if chi-sq >> L (the df).
    print(f"   row uniformity: chi-sq/df = {row_chisq/(L-1):.4f}  (>>1 means highly non-uniform)", flush=True)
    print(f"   col uniformity: chi-sq/df = {col_chisq/(L-1):.4f}", flush=True)

    # ============================================================
    # Test B: 2D autocorrelation peak via FFT
    # ============================================================
    print()
    print(">> Test B: 2D autocorrelation via FFT (looking for structural shifts)", flush=True)
    uncov_f = uncov.astype(np.float32)
    F = np.fft.fft2(uncov_f)
    # Autocorrelation = ifft(|F|^2)
    P = np.abs(F) ** 2
    # P[0,0] = N^2 (sum), main peak.
    # Off-peak: if structure, secondary peaks; if random, ~uniform.
    P_off = P.copy()
    P_off[0, 0] = 0
    max_off = float(P_off.max())
    p00 = float(P[0, 0])
    # Mean off-peak power
    mean_off = float(P_off.mean())
    # Peak ratio: max_off / mean_off. If > 100, strong structure.
    ratio = max_off / mean_off if mean_off > 0 else float('inf')
    # Find location of max_off
    idx = np.argmax(P_off)
    k_max, l_max = idx // L, idx % L
    print(f"   P[0,0] = {p00:.2e}  (= N^2 = {n_uncov**2:.2e}, sanity)", flush=True)
    print(f"   max off-peak |F|^2 = {max_off:.2e} at (k={k_max}, l={l_max})", flush=True)
    print(f"   mean off-peak |F|^2 = {mean_off:.2e}", flush=True)
    print(f"   peak ratio: {ratio:.4f}  (>100 => strong structure; ~1 => random)", flush=True)

    # ============================================================
    # Test C: entropy + comparison to independence null model
    # ============================================================
    print()
    print(">> Test C: entropy vs null", flush=True)
    # Under independence (CRT random product of complements):
    # Expected uncovered fraction = prod_p (1 - 1/lcm_p) over our 31 candidates.
    p_per_lcm = [(1.0 - 1.0/lcm(d2, d3)) for (p, d2, d3) in candidates]
    expected_uncov_frac = float(np.prod(p_per_lcm))
    measured_frac = n_uncov / (L * L)
    measured_int_frac = n_uncov / interior
    print(f"   independence prediction (uncov frac of TORUS): {expected_uncov_frac:.6f}", flush=True)
    print(f"   measured (uncov frac of TORUS): {measured_frac:.6f}", flush=True)
    print(f"   measured (uncov frac of INTERIOR): {measured_int_frac:.6f}", flush=True)
    # Ratio: measured / expected. Heuristic should give measured < expected (greedy beats indep).
    ratio_uncov = measured_frac / expected_uncov_frac
    print(f"   measured / expected = {ratio_uncov:.4f}  (<1 means greedy beat indep)", flush=True)

    # ============================================================
    # Test D: single-prime extension test
    # ============================================================
    # For primes q not in current 31 (i.e., q with ord_q(2) does NOT divide 5040 or ord_q(3) does NOT divide 5040,
    # or both don't divide 5040), check what fraction of uncov cells could be covered by ONE coset of q.
    # We want q such that uncov is concentrated in ONE coset of (2^k 3^l mod q).
    # If found: q is a single-prime extension that closes a large chunk of the residual.
    print()
    print(">> Test D: single-prime extension test (primes q outside current set)", flush=True)
    # Search primes q <= PMAX_FOR_EXTENSION not in current 31 candidates.
    current_p_set = set(p for (p, _, _) in candidates)
    # Sample candidates: primes with both orders > some threshold but not dividing 5040.
    # For each such q, check max coverage by one coset on the residual.
    # Cost: per prime q, O(L^2) cells to compute label, but we only need uncov cells.
    # Faster: extract uncov cells as list, evaluate per (K, L) the coset label mod q.
    K_arr, L_arr = np.where(uncov)
    print(f"   uncov cells: {len(K_arr):,}", flush=True)
    n_test = 0
    best_q_info = None
    print(f"   testing primes q <= {PMAX_FOR_EXTENSION} not in current set...", flush=True)
    for q in primerange(5, PMAX_FOR_EXTENSION + 1):
        if q in current_p_set or q in (2, 3):
            continue
        # Compute ord_q(2), ord_q(3) only if cheap enough; could be expensive.
        # Heuristic: only test primes where both 2 and 3 have small orders.
        # Save time: pow(2, L, q) and pow(3, L, q). If both == 1, q would already be in our set.
        # So q NOT in current set means at least one of 2,3 has order NOT dividing 5040.
        # For coset count: we need lcm(d2_q, d3_q). It can be up to q-1.
        # For uncovered cells, count via 2^K * 3^L mod q.
        d2q = n_order(2, q) if gcd(2, q) == 1 else None
        d3q = n_order(3, q) if gcd(3, q) == 1 else None
        if d2q is None or d3q is None:
            continue
        # Coset of (K, L) under q is (2^K * 3^L) mod q.
        # For each uncovered cell, compute this value. Bincount.
        # Vectorize: precompute pow_2_mod[k] = pow(2,k,q) for k in 0..d2q-1
        # Then for K in K_arr, pow_2_mod[K % d2q] gives 2^K mod q.
        pow2 = np.array([pow(2, k, q) for k in range(d2q)], dtype=np.int64)
        pow3 = np.array([pow(3, l, q) for l in range(d3q)], dtype=np.int64)
        v2 = pow2[K_arr % d2q]
        v3 = pow3[L_arr % d3q]
        labels_q = (v2 * v3) % q
        # Best coset covers max count of uncov cells
        counts = np.bincount(labels_q, minlength=q)
        c_best = int(np.argmax(counts))
        max_count = int(counts[c_best])
        frac = max_count / len(K_arr)
        n_test += 1
        if best_q_info is None or max_count > best_q_info["coverage_count"]:
            best_q_info = {
                "q": q, "d2q": d2q, "d3q": d3q,
                "coverage_count": max_count, "coverage_frac": frac,
                "best_coset": c_best,
            }
        if n_test % 500 == 0:
            print(f"   ... tested {n_test} primes, best so far: q={best_q_info['q']} covers {best_q_info['coverage_frac']*100:.2f}% of uncov", flush=True)
        if n_test >= 5000:
            print(f"   ... stopping at 5000 prime tests for time budget", flush=True)
            break

    print(f"   total primes tested: {n_test}", flush=True)
    if best_q_info:
        print(f"   best extension prime: q={best_q_info['q']} (d2_q={best_q_info['d2q']}, d3_q={best_q_info['d3q']})", flush=True)
        print(f"     best coset covers {best_q_info['coverage_count']:,} of {len(K_arr):,} uncov cells = {best_q_info['coverage_frac']*100:.2f}%", flush=True)

    # ============================================================
    # Verdict
    # ============================================================
    print()
    print("================ R7 RESULT ================", flush=True)
    print(f"L = {L}, |candidates_in_set| = {len(candidates)}", flush=True)
    print(f"uncov cells = {n_uncov:,} ({n_uncov/interior*100:.2f}% of interior)", flush=True)
    print(f"row uniformity chi-sq/df = {row_chisq/(L-1):.4f}", flush=True)
    print(f"col uniformity chi-sq/df = {col_chisq/(L-1):.4f}", flush=True)
    print(f"FFT peak ratio = {ratio:.4f}", flush=True)
    print(f"measured/expected uncov fraction = {ratio_uncov:.4f}", flush=True)
    if best_q_info:
        print(f"best single-prime extension: q={best_q_info['q']} covers {best_q_info['coverage_frac']*100:.2f}% of uncov", flush=True)

    # Structural vs random verdict
    structural_signals = 0
    if row_chisq/(L-1) > 5:
        structural_signals += 1
    if col_chisq/(L-1) > 5:
        structural_signals += 1
    if ratio > 50:
        structural_signals += 1
    if best_q_info and best_q_info["coverage_frac"] > 0.30:
        structural_signals += 1
    if structural_signals >= 2:
        verdict = "STRUCTURAL"
    else:
        verdict = "RANDOM_LIKE"
    print(f"VERDICT: {verdict} ({structural_signals}/4 structural signals)", flush=True)

    out = {
        "L": L,
        "n_candidates": len(candidates),
        "n_uncov": n_uncov,
        "uncov_frac_interior": n_uncov / interior,
        "row_chisq_per_df": row_chisq / (L - 1),
        "col_chisq_per_df": col_chisq / (L - 1),
        "fft_peak_ratio": ratio,
        "measured_over_expected_uncov_frac": ratio_uncov,
        "best_extension_q": best_q_info,
        "primes_tested_for_extension": n_test,
        "structural_signals": structural_signals,
        "verdict": verdict,
        "elapsed_sec": time.time() - t0,
    }
    with open("step3_r7_result.json", "w") as f:
        json.dump(out, f, indent=2)
    print(f">> Saved (total {time.time()-t0:.1f}s)", flush=True)

if __name__ == "__main__":
    main()
