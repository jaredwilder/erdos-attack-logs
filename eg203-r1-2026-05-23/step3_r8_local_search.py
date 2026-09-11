"""
EG203 R8 (revised) — local-search improvement on greedy at M ∈ {144, 720, 5040}.

Algorithm:
  1. Run greedy → initial coset assignment {(p, c_p)}.
  2. For each prime p_i, try every alternative coset c'_p in {0..lcm_p-1} (mapping to the actual
     coset IDs from base_coset_labels). Recompute total coverage with p_i swapped.
  3. If best swap improves: accept, restart loop.
  4. Stop when no improving swap → LOCAL OPTIMUM.

Local-opt gives a tighter bound on integer C* than greedy. If local-opt ≈ greedy → greedy is
near-optimal, structural barrier confirmed.

Memory: 2D bool covered (L,L); per swap, rebuild covered from scratch via 31-prime union.
For M=5040, that's ~25M cells × 31 primes × set ops. Vectorizable via reshape+sum trick.
"""

import sys
import numpy as np
from sympy import isprime, n_order, primerange
from math import gcd, lcm
import json
import time

sys.stdout.reconfigure(line_buffering=True)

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

def coset_mask_2d(p, d2, d3, c, L):
    labels = base_coset_labels(p, d2, d3)
    block_match = (labels == c)
    k_mod_arr = np.arange(L) % d2
    l_mod_arr = np.arange(L) % d3
    mask = block_match[k_mod_arr[:, None], l_mod_arr[None, :]]
    return mask

def total_covered_from_assignment(L, assignment, candidates):
    """assignment: dict p -> c. Returns 2D covered (L,L) and interior coverage fraction."""
    covered = np.zeros((L, L), dtype=bool)
    for (p, d2, d3) in candidates:
        c = assignment.get(p)
        if c is None:
            continue
        m = coset_mask_2d(p, d2, d3, c, L)
        covered |= m
    # interior coverage
    interior_count = (L - 1) * (L - 1)
    covered_interior = covered.copy()
    covered_interior[0, :] = False
    covered_interior[:, 0] = False
    n_int = int(covered_interior.sum())
    return covered, n_int / interior_count

def greedy_assignment(L, candidates):
    uncov = np.ones((L, L), dtype=bool)
    uncov[0, :] = False
    uncov[:, 0] = False
    assignment = {}
    used = set()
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
        p_, c_, _ = best
        d2_, d3_ = next((d2, d3) for (pp, d2, d3) in candidates if pp == p_)
        m = coset_mask_2d(p_, d2_, d3_, c_, L)
        uncov &= ~m
        assignment[p_] = c_
        used.add(p_)
        if it > 200:
            break
    return assignment

def local_search(L, candidates, init_assignment, max_iters=10):
    """Try swapping each prime's coset for alternatives. Accept best improvement. Repeat."""
    assignment = dict(init_assignment)
    _, base_cov = total_covered_from_assignment(L, assignment, candidates)
    print(f"   start local search: greedy cov = {base_cov:.6f}", flush=True)

    for outer in range(max_iters):
        best_swap = None
        best_new_cov = base_cov
        for (p, d2, d3) in candidates:
            current_c = assignment.get(p)
            labels = base_coset_labels(p, d2, d3)
            unique_c = sorted(set(int(v) for v in labels.ravel()))
            for c_alt in unique_c:
                if c_alt == current_c:
                    continue
                # try swap
                tentative = dict(assignment)
                tentative[p] = c_alt
                _, cov = total_covered_from_assignment(L, tentative, candidates)
                if cov > best_new_cov + 1e-10:
                    best_new_cov = cov
                    best_swap = (p, current_c, c_alt, cov)
        if best_swap is None:
            print(f"   outer iter {outer+1}: no improving swap; LOCAL OPTIMUM at {base_cov:.6f}", flush=True)
            break
        p, c_old, c_new, cov = best_swap
        assignment[p] = c_new
        gain_pp = (cov - base_cov) * 100
        base_cov = cov
        print(f"   outer iter {outer+1}: swap p={p} {c_old}->{c_new}  new_cov={cov:.6f}  gain={gain_pp:+.4f} pp", flush=True)
    return assignment, base_cov

def main():
    t0 = time.time()
    print(">> EG203 R8 (revised): local-search improvement on greedy", flush=True)
    results = {}
    for M in [144, 720, 2520, 5040]:
        print(f"\n>> M = {M}", flush=True)
        cands = enumerate_candidates(M, 200000)
        print(f"   |candidates| = {len(cands)}", flush=True)
        t1 = time.time()
        g = greedy_assignment(M, cands)
        _, g_cov = total_covered_from_assignment(M, g, cands)
        print(f"   greedy coverage = {g_cov:.6f}  ({time.time()-t1:.1f}s)", flush=True)
        t1 = time.time()
        ls_assign, ls_cov = local_search(M, cands, g, max_iters=20)
        print(f"   local-search coverage = {ls_cov:.6f}  ({time.time()-t1:.1f}s)", flush=True)
        gain_pp = (ls_cov - g_cov) * 100
        results[f"M={M}"] = {
            "M": M, "n_candidates": len(cands),
            "greedy_coverage": float(g_cov),
            "local_search_coverage": float(ls_cov),
            "lift_pp": float(gain_pp),
        }
        print(f"   LIFT: +{gain_pp:.4f} pp from greedy to local-opt", flush=True)
    print()
    print("================ R8 SUMMARY ================", flush=True)
    print(f"{'M':>6} {'|cand|':>8} {'greedy':>10} {'local_opt':>11} {'lift_pp':>10}", flush=True)
    for key, r in results.items():
        print(f"{r['M']:>6} {r['n_candidates']:>8} {r['greedy_coverage']:>10.6f} "
              f"{r['local_search_coverage']:>11.6f} {r['lift_pp']:>+10.4f}", flush=True)
    out = {"results": results, "elapsed_sec": time.time() - t0}
    with open("step3_r8_result.json", "w") as f:
        json.dump(out, f, indent=2)
    print(f">> Saved (total {time.time()-t0:.1f}s)", flush=True)

if __name__ == "__main__":
    main()
