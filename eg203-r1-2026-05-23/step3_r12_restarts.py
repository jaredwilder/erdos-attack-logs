"""
EG203 R12 — multi-restart sample-greedy with extended Pmax.

Test: at M=720720, run sample-based greedy with N=20 random restarts
(shuffled prime evaluation order). Pmax=5M for wider candidate set.

If some restart materially exceeds canonical greedy: algorithmic edge has
hidden variance.

If all restarts converge to similar: trajectory is robust at this M.
"""

import sys
import time
import json
import numpy as np
from sympy import isprime, n_order, primerange
from math import gcd, lcm

sys.stdout.reconfigure(line_buffering=True)

PMAX_CANDIDATES = 5_000_000
M = 720720
N_RESTARTS = 20
SAMPLE_N = 200_000

def enumerate_candidates(L2, L3, Pmax):
    out = []
    for p in primerange(5, Pmax + 1):
        if pow(2, L2, p) != 1 or pow(3, L3, p) != 1:
            continue
        d2 = n_order(2, p)
        d3 = n_order(3, p)
        out.append((p, d2, d3))
    return out

def sample_greedy_run(M, candidates_order, sample_K, sample_L, rng):
    """Single greedy run with a specific prime ordering. Returns coverage."""
    n_samples = len(sample_K)
    # Per-prime sample labels (precomputed below)
    L = M
    covered = np.zeros(n_samples, dtype=bool)
    used = set()
    # For each iteration: scan REMAINING candidates IN GIVEN ORDER, pick the
    # one with the best max-coset score. This is canonical greedy with reordering
    # of tie-breaks — same result as canonical-greedy if no ties.
    chosen = []
    while True:
        best = (None, None, 0)
        uncov = ~covered
        for (p, d2, d3, labels) in candidates_order:
            if p in used:
                continue
            masked = labels[uncov]
            cnts = np.bincount(masked, minlength=p)
            c_best = int(np.argmax(cnts))
            cnt = int(cnts[c_best])
            if cnt > best[2]:
                best = (p, c_best, cnt)
        if best[0] is None or best[2] == 0:
            break
        p_, c_, s_ = best
        labels_chosen = next(lab for (pp, _, _, lab) in candidates_order if pp == p_)
        covered |= (labels_chosen == c_)
        used.add(p_)
        chosen.append({"p": p_, "c": c_})
        if len(chosen) > 200:
            break
    return float(covered.sum() / n_samples), chosen

def main():
    t0 = time.time()
    print(f">> EG203 R12: multi-restart sample-greedy at M={M}", flush=True)
    print(f"   Pmax_candidates = {PMAX_CANDIDATES}, sample_N = {SAMPLE_N}, restarts = {N_RESTARTS}", flush=True)

    print(">> Enumerating candidates...", flush=True)
    cands = enumerate_candidates(M, M, PMAX_CANDIDATES)
    S = sum(1.0 / lcm(d2, d3) for (p, d2, d3) in cands)
    indep_pred = 1.0 - np.exp(-S)
    print(f"   |candidates| = {len(cands)}  S(M) = {S:.6f}  indep_pred = {indep_pred:.4f}", flush=True)

    print(">> Drawing sample of (K, L) pairs...", flush=True)
    master_rng = np.random.default_rng(seed=20260523)
    sample_K = master_rng.integers(1, M, size=SAMPLE_N, dtype=np.int64)
    sample_L = master_rng.integers(1, M, size=SAMPLE_N, dtype=np.int64)
    print(f"   sample: K in [1, {M-1}], L in [1, {M-1}], n = {SAMPLE_N:,}", flush=True)

    print(">> Precomputing per-prime sample coset labels (this is the costly step)...", flush=True)
    t1 = time.time()
    cands_with_labels = []
    for (p, d2, d3) in cands:
        pow2 = np.array([pow(2, int(k), p) for k in range(d2)], dtype=np.int64)
        pow3 = np.array([pow(3, int(l), p) for l in range(d3)], dtype=np.int64)
        K_idx = sample_K % d2
        L_idx = sample_L % d3
        labels = (pow2[K_idx] * pow3[L_idx]) % p
        cands_with_labels.append((p, d2, d3, labels.astype(np.int32)))
    print(f"   precomputed in {time.time()-t1:.1f}s", flush=True)

    coverages = []
    for restart in range(N_RESTARTS):
        rng = np.random.default_rng(seed=20260523 + restart * 17)
        # Shuffle candidate order
        order = list(cands_with_labels)
        rng.shuffle(order)
        # Run greedy with this order
        t1 = time.time()
        cov, chosen = sample_greedy_run(M, order, sample_K, sample_L, rng)
        elapsed = time.time() - t1
        print(f"   restart {restart+1:2d}: cov = {cov:.6f}  primes_used = {len(chosen)}  ({elapsed:.1f}s)", flush=True)
        coverages.append(cov)

    print()
    print("================ R12 SUMMARY ================", flush=True)
    print(f"M = {M:,}, |candidates| = {len(cands)}, S(M) = {S:.4f}", flush=True)
    print(f"indep_pred = {indep_pred:.4f}", flush=True)
    print(f"trajectory pred = {indep_pred + 0.077:.4f}", flush=True)
    print(f"R11 measurement = 0.7910", flush=True)
    print(f"N_restarts = {N_RESTARTS}, Pmax = {PMAX_CANDIDATES}", flush=True)
    print(f"coverage min = {min(coverages):.6f}", flush=True)
    print(f"coverage max = {max(coverages):.6f}", flush=True)
    print(f"coverage mean = {np.mean(coverages):.6f}", flush=True)
    print(f"coverage std = {np.std(coverages):.6f}", flush=True)
    print(f"variance range = {(max(coverages) - min(coverages))*100:.4f} pp", flush=True)

    out = {
        "M": M, "Pmax": PMAX_CANDIDATES, "n_candidates": len(cands),
        "S_M": S, "indep_pred": indep_pred, "traj_pred": indep_pred + 0.077,
        "N_restarts": N_RESTARTS, "sample_N": SAMPLE_N,
        "coverages": [float(c) for c in coverages],
        "coverage_min": float(min(coverages)),
        "coverage_max": float(max(coverages)),
        "coverage_mean": float(np.mean(coverages)),
        "coverage_std": float(np.std(coverages)),
        "elapsed_sec": time.time() - t0,
    }
    with open("step3_r12_result.json", "w") as f:
        json.dump(out, f, indent=2)
    print(f">> Saved (total {time.time()-t0:.1f}s)", flush=True)

if __name__ == "__main__":
    main()
