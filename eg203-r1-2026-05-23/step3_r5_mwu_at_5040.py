"""
EG203 R5 — MWU vs greedy at L2=L3=5040.

MWU per erdos.txt:
  W = ones(L2*L3)  (interior masked to 0 outside; weights kept on interior only)
  loop:
    For each remaining prime p, for each coset c: score = sum(W over hit cells)
    Pick (p*, c*) = argmax score
    W *= (1 - beta * indicator(hit by (p*, c*)))   # f_{c,m} ∈ {0,1} here
  Track:
    - L_inf = max(W)  (per erdos.txt — drives toward 0 if cover possible)
    - coverage = fraction of interior cells with W < threshold (i.e., hit at least once)

Compare against greedy (binary uncovered) from R4.
Run for beta ∈ {0.95, 0.99, 1.0}.
beta=1.0 should degenerate to greedy (full decay → covered cells effectively gone).
"""

import sys
from sympy import isprime, n_order, primerange
from math import gcd, lcm
import numpy as np
import json
import time

sys.stdout.reconfigure(line_buffering=True)

L2 = 5040
L3 = 5040
PMAX = 200000

def enumerate_candidates(L2, L3, Pmax):
    out = []
    for p in primerange(5, Pmax + 1):
        if p in (2, 3):
            continue
        if pow(2, L2, p) != 1:
            continue
        if pow(3, L3, p) != 1:
            continue
        d2 = n_order(2, p)
        d3 = n_order(3, p)
        out.append((p, d2, d3))
    return out

def build_cmap(p, d2, d3, L2, L3):
    powers2 = np.array([pow(2, k, p) for k in range(d2)], dtype=np.int64)
    powers3 = np.array([pow(3, l, p) for l in range(d3)], dtype=np.int64)
    base = (powers2[:, None] * powers3[None, :]) % p  # (d2, d3)
    K_mod = np.arange(L2) % d2
    L_mod = np.arange(L3) % d3
    cmap_p = base[K_mod[:, None], L_mod[None, :]].astype(np.int32).ravel()
    return cmap_p

def run_mwu(candidates, prime_cmaps, beta, interior_mask, label=""):
    """
    MWU loop: pick (p,c) maximizing weighted score; decay W by (1 - beta) on hit cells.
    Track L_inf max W and coverage (fraction of interior cells hit at least once).
    """
    print(f"\n>> [{label}] MWU run with beta={beta}", flush=True)
    n_cells = interior_mask.size
    W = np.ones(n_cells, dtype=np.float64)
    # Outside interior: set W=0 (we don't care about those cells)
    W[~interior_mask] = 0.0
    hit_at_least_once = np.zeros(n_cells, dtype=bool)

    chosen = []
    used_primes = set()
    iteration = 0
    while True:
        iteration += 1
        best_p = None
        best_c = None
        best_score = -1
        # score (p, c) = sum of W over cells with cmap_p == c
        for (p, d2, d3) in candidates:
            if p in used_primes:
                continue
            cmap_p = prime_cmaps[p]
            scores = np.bincount(cmap_p, weights=W, minlength=p)
            c_best = int(np.argmax(scores))
            s = float(scores[c_best])
            if s > best_score:
                best_score = s
                best_p = p
                best_c = c_best
        if best_p is None or best_score <= 0:
            break
        # Decay W on hit cells
        cmap_p = prime_cmaps[best_p]
        hit_mask = (cmap_p == best_c)
        # Only decay cells inside interior
        hit_mask &= interior_mask
        if beta >= 1.0:
            W[hit_mask] = 0.0
        else:
            W[hit_mask] *= (1.0 - beta)
        hit_at_least_once |= hit_mask
        used_primes.add(best_p)
        cov = int(hit_at_least_once.sum())
        L_inf = float(W[interior_mask].max())
        d2_, d3_ = next((d2_, d3_) for (p_, d2_, d3_) in candidates if p_ == best_p)
        chosen.append({"prime": best_p, "coset": best_c, "score": best_score,
                       "iter": iteration, "d2": d2_, "d3": d3_, "lcm": lcm(d2_, d3_),
                       "coverage_after": cov, "L_inf_after": L_inf})
        print(f"   iter {iteration:3d}: p={best_p:6d} (lcm={lcm(d2_,d3_):4d}) c={best_c:6d}  "
              f"score={best_score:12,.4f}  cov={cov:9,d} ({cov/int(interior_mask.sum())*100:5.2f}%)  "
              f"Linf={L_inf:.4e}", flush=True)
        if iteration > 200:
            print("   safety stop at 200 iterations", flush=True)
            break
        # Stop condition: if all primes used or all interior cells hit (cover achieved)
        if cov == int(interior_mask.sum()):
            break

    cov = int(hit_at_least_once.sum())
    interior_total = int(interior_mask.sum())
    L_inf = float(W[interior_mask].max()) if interior_total > 0 else 0.0
    return {
        "beta": beta,
        "iterations": iteration,
        "primes_used": len(used_primes),
        "coverage_cells": cov,
        "interior_cells": interior_total,
        "coverage_fraction": cov / interior_total if interior_total > 0 else 0.0,
        "L_inf_final": L_inf,
        "chosen": chosen,
    }

def main():
    t0 = time.time()
    print(f">> EG203 R5: MWU vs greedy at L2=L3={L2}, Pmax={PMAX}", flush=True)
    candidates = enumerate_candidates(L2, L3, PMAX)
    print(f"   |candidates| = {len(candidates)}", flush=True)
    S = sum(1.0 / lcm(d2, d3) for (p, d2, d3) in candidates)
    print(f"   S(M) = {S:.6f}, predicted independence coverage 1 - exp(-S) = {1 - np.exp(-S):.4f}", flush=True)

    # Build interior mask
    print(">> Building interior mask...", flush=True)
    interior = np.ones(L2 * L3, dtype=bool)
    interior[:L3] = False  # row k=0
    interior[::L3] = False  # col l=0
    print(f"   interior cells = {int(interior.sum()):,}", flush=True)

    print(">> Precomputing per-prime coset maps...", flush=True)
    prime_cmaps = {}
    for (p, d2, d3) in candidates:
        prime_cmaps[p] = build_cmap(p, d2, d3, L2, L3)
    print(f"   precomputed in {time.time()-t0:.1f}s "
          f"({sum(c.nbytes for c in prime_cmaps.values())/1e6:.0f} MB)", flush=True)

    results = {}
    for beta in [1.0, 0.99, 0.95]:
        results[f"beta_{beta}"] = run_mwu(candidates, prime_cmaps, beta, interior, label=f"beta={beta}")

    print()
    print("================ R5 SUMMARY ================", flush=True)
    print(f"L2 = L3 = {L2},  S(M) = {S:.4f},  Indep pred = {1-np.exp(-S):.4f}", flush=True)
    print(f"{'config':>14} {'coverage':>12} {'primes':>8} {'iters':>6} {'L_inf':>14}", flush=True)
    print(f"{'(reference)':>14} {'greedy/R4':>12} {'31':>8} {'31':>6} {'N/A':>14}", flush=True)
    print(f"{'(reference)':>14} {'71.72%':>12}", flush=True)
    for key, r in results.items():
        print(f"{key:>14} {r['coverage_fraction']*100:>11.2f}% {r['primes_used']:>8d} "
              f"{r['iterations']:>6d} {r['L_inf_final']:>14.4e}", flush=True)

    out = {
        "L2": L2, "L3": L3, "Pmax": PMAX,
        "n_candidates": len(candidates),
        "S_M": S,
        "independence_prediction": float(1.0 - np.exp(-S)),
        "results": results,
        "elapsed_sec": time.time() - t0,
    }
    with open("step3_r5_result.json", "w") as f:
        json.dump(out, f, indent=2)
    print(f">> Saved step3_r5_result.json (elapsed {time.time()-t0:.1f}s)", flush=True)

if __name__ == "__main__":
    main()
