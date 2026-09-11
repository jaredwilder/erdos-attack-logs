"""
EG203 R11 — sampling-based coverage at large M.

For M values too large for full bitset (M >= 360360, torus >= 130B cells),
estimate greedy coverage via uniform sampling.

Method:
  1. Run a SAMPLE-BASED greedy: at each iteration, pick the (prime, coset) maximizing
     sample-estimated new-coverage.
  2. Sample uses N=200K cells uniformly drawn from interior of Z/L x Z/L.
  3. Track coverage via the sample's covered-bit.

This is biased (greedy on sample != greedy on full torus), but gives an estimator.

Compare to R6 trajectory: greedy = (1 - exp(-S(M))) + edge, edge ≈ 0.077.
"""

import sys
import time
import json
import numpy as np
from sympy import isprime, n_order, primerange
from math import gcd, lcm

sys.stdout.reconfigure(line_buffering=True)

PMAX_CANDIDATES = 500_000
SAMPLE_N = 500_000

def enumerate_candidates(L2, L3, Pmax):
    out = []
    for p in primerange(5, Pmax + 1):
        if pow(2, L2, p) != 1 or pow(3, L3, p) != 1:
            continue
        d2 = n_order(2, p)
        d3 = n_order(3, p)
        out.append((p, d2, d3))
    return out

def sample_greedy(M, candidates, n_samples, rng):
    L = M
    # Sample uniformly from interior: (K, L_) with K in [1, L-1], L_ in [1, L-1]
    Ks = rng.integers(1, L, size=n_samples, dtype=np.int64)
    Ls = rng.integers(1, L, size=n_samples, dtype=np.int64)

    # For each (prime, coset) pair, compute which sampled cells fall in it.
    # Precompute per-prime coset assignment for the SAMPLE: shape (n_primes, n_samples).
    # Memory: 31×500K = 15M int32 — fine.

    print(f"   sample size: {n_samples:,}", flush=True)
    print(f"   precomputing per-prime sample coset labels...", flush=True)
    sample_labels = {}  # p -> array of len n_samples, dtype int32, coset id
    for (p, d2, d3) in candidates:
        # coset = (2^K * 3^L) mod p
        pow2 = np.array([pow(2, int(k), p) for k in range(d2)], dtype=np.int64)
        pow3 = np.array([pow(3, int(l), p) for l in range(d3)], dtype=np.int64)
        K_idx = Ks % d2
        L_idx = Ls % d3
        v2 = pow2[K_idx]
        v3 = pow3[L_idx]
        labels = (v2 * v3) % p
        sample_labels[p] = labels.astype(np.int32)

    # Initialize covered bitset on SAMPLE
    covered = np.zeros(n_samples, dtype=bool)
    chosen = []
    used = set()
    it = 0
    while True:
        it += 1
        best = (None, None, 0)
        uncov_idx = ~covered
        for (p, d2, d3) in candidates:
            if p in used:
                continue
            labels = sample_labels[p]
            # score for each coset c = count of uncov samples with labels==c
            # bincount with mask:
            masked = labels[uncov_idx]
            counts = np.bincount(masked, minlength=p)
            c_best = int(np.argmax(counts))
            cnt = int(counts[c_best])
            if cnt > best[2]:
                best = (p, c_best, cnt)
        if best[0] is None or best[2] == 0:
            break
        p_, c_, s_ = best
        labels = sample_labels[p_]
        covered |= (labels == c_)
        used.add(p_)
        d2_, d3_ = next((d2, d3) for (pp, d2, d3) in candidates if pp == p_)
        chosen.append({"p": p_, "c": c_, "lcm": lcm(d2_, d3_), "new": s_})
        cov_frac = covered.sum() / n_samples
        print(f"   iter {it:3d}: p={p_:7d} (lcm={lcm(d2_,d3_):4d}) c={c_:6d}  "
              f"new_sample={s_:7d}  est_cov={cov_frac:.4f}", flush=True)
        if it > 300:
            break

    cov_frac = float(covered.sum() / n_samples)
    return cov_frac, chosen

def main():
    t0 = time.time()
    print(">> EG203 R11: sampling-based coverage at large M", flush=True)

    M_SEQ = [25200, 360360, 720720]
    rng = np.random.default_rng(seed=20260523)
    rows = []
    for M in M_SEQ:
        print(f"\n>> M = {M:,}", flush=True)
        cands = enumerate_candidates(M, M, PMAX_CANDIDATES)
        S = sum(1.0 / lcm(d2, d3) for (p, d2, d3) in cands)
        print(f"   |candidates| = {len(cands)}  S(M)={S:.4f}  indep_pred={1-np.exp(-S):.4f}", flush=True)
        print(f"   trajectory pred: greedy = 1-exp(-S) + 0.077 = {1-np.exp(-S)+0.077:.4f}", flush=True)
        t1 = time.time()
        cov, chosen = sample_greedy(M, cands, SAMPLE_N, rng)
        print(f"   sample-greedy coverage est = {cov:.6f}  ({time.time()-t1:.1f}s)", flush=True)
        edge = cov - (1 - np.exp(-S))
        rows.append({
            "M": M, "n_candidates": len(cands), "S": S,
            "indep_pred": float(1 - np.exp(-S)),
            "traj_pred": float(1 - np.exp(-S) + 0.077),
            "sample_greedy_cov": cov,
            "edge_pp": float(edge * 100),
            "primes_used": len(chosen),
        })

    print()
    print("================ R11 SUMMARY ================", flush=True)
    print(f"{'M':>10} {'|cand|':>8} {'S(M)':>8} {'indep':>10} {'traj_pred':>10} "
          f"{'sample_cov':>10} {'edge_pp':>10}", flush=True)
    for r in rows:
        print(f"{r['M']:>10,} {r['n_candidates']:>8} {r['S']:>8.4f} {r['indep_pred']:>10.4f} "
              f"{r['traj_pred']:>10.4f} {r['sample_greedy_cov']:>10.4f} {r['edge_pp']:>+10.2f}", flush=True)

    out = {"rows": rows, "Pmax_candidates": PMAX_CANDIDATES, "sample_N": SAMPLE_N,
           "elapsed_sec": time.time() - t0}
    with open("step3_r11_result.json", "w") as f:
        json.dump(out, f, indent=2)
    print(f">> Saved (total {time.time()-t0:.1f}s)", flush=True)

if __name__ == "__main__":
    main()
