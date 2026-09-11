"""
EG203 R38 — exhaustive BnB at larger M.
Set MAIN_M below. Configured for M ∈ {240, 360, 720} (try in increasing order).
"""

import sys, time, json, os
from sympy import n_order, primerange
from math import lcm
import numpy as np

sys.stdout.reconfigure(line_buffering=True)
MAIN_M = int(os.environ.get("EG203_M", "720"))

def enumerate_candidates(M, Pmax=200000):
    out = []
    for p in primerange(5, Pmax + 1):
        if pow(2, M, p) != 1 or pow(3, M, p) != 1: continue
        d2 = n_order(2, p); d3 = n_order(3, p)
        out.append((p, d2, d3, lcm(d2, d3)))
    return out

def build_coset_bitsets(M, p, d2, d3):
    powers2 = np.array([pow(2, k, p) for k in range(d2)], dtype=np.int64)
    powers3 = np.array([pow(3, l, p) for l in range(d3)], dtype=np.int64)
    labels = (powers2[:, None] * powers3[None, :]) % p
    K_mod = np.arange(M) % d2
    L_mod = np.arange(M) % d3
    result = []
    for v in sorted(set(labels.flat)):
        block_match = (labels == v)
        mask = block_match[K_mod[:, None], L_mod[None, :]].copy()
        mask[0, :] = False; mask[:, 0] = False
        flat = np.ascontiguousarray(mask).ravel()
        n_words = (len(flat) + 63) // 64
        bs = np.packbits(flat, bitorder='little').view(np.uint64)
        bs_full = np.zeros(n_words, dtype=np.uint64)
        bs_full[:len(bs)] = bs
        result.append((int(v), bs_full))
    return result

def popcount(bs):
    return int(np.bitwise_count(bs).sum())

def main():
    M = MAIN_M
    t0 = time.time()
    print(f">> EG203 R38: TIGHT-LB BnB at M={M}", flush=True)

    cands = enumerate_candidates(M)
    print(f">> {len(cands)} candidates: {[c[0] for c in cands]}", flush=True)
    S = sum(1/c[3] for c in cands)
    print(f">> S(M={M}) = {S:.4f}, density {'sufficient' if S>=1 else 'INSUFFICIENT (S<1)'}", flush=True)

    prime_cosets = []
    for (p, d2, d3, L) in cands:
        bs_list = build_coset_bitsets(M, p, d2, d3)
        prime_cosets.append((p, bs_list))
        print(f"   p={p:6d} ({len(bs_list)} cosets, each covers {popcount(bs_list[0][1])})", flush=True)
    total_space = 1
    for (p, bs_list) in prime_cosets:
        total_space *= len(bs_list)
    print(f">> Total enumeration space: {total_space:,}", flush=True)

    interior = (M - 1) * (M - 1)
    universe = np.ones((M, M), dtype=bool)
    universe[0, :] = False; universe[:, 0] = False
    flat = np.ascontiguousarray(universe).ravel()
    n_words = (len(flat) + 63) // 64
    bs = np.packbits(flat, bitorder='little').view(np.uint64)
    universe_bs = np.zeros(n_words, dtype=np.uint64); universe_bs[:len(bs)] = bs
    print(f">> Universe interior: {popcount(universe_bs)} (expect {interior})", flush=True)

    order = sorted(range(len(prime_cosets)), key=lambda i: -popcount(prime_cosets[i][1][0][1]))
    ordered = [prime_cosets[i] for i in order]
    print(">> Order:", [(p, len(bs_list)) for (p, bs_list) in ordered], flush=True)

    best_X = [interior + 1]
    best_assignment = [None]
    nodes = [0]
    pruned = [0]
    log_every = 20000
    TIMEOUT_SEC = int(os.environ.get("EG203_TIMEOUT", "3600"))  # 1 hour default

    def bnb(idx, uncov_bs, uncov_count, assignment):
        nodes[0] += 1
        if nodes[0] % log_every == 0:
            elapsed = time.time() - t0
            print(f"   nodes={nodes[0]:,} pruned={pruned[0]:,} best_X={best_X[0]} "
                  f"depth={idx} ({elapsed:.1f}s)", flush=True)
            if elapsed > TIMEOUT_SEC:
                raise TimeoutError("Bench timeout reached")

        if idx == len(ordered):
            if uncov_count < best_X[0]:
                best_X[0] = uncov_count
                best_assignment[0] = list(assignment)
                print(f"   *** NEW BEST: X = {uncov_count}", flush=True)
            return

        # TIGHT LB: per remaining prime, max popcount(coset & uncov)
        tight_upper = 0
        for j in range(idx, len(ordered)):
            _, bs_list_j = ordered[j]
            mx = 0
            for (_v, bs_j) in bs_list_j:
                pc = popcount(bs_j & uncov_bs)
                if pc > mx: mx = pc
            tight_upper += mx
        lb = max(0, uncov_count - tight_upper)
        if lb >= best_X[0]:
            pruned[0] += 1
            return

        p, bs_list = ordered[idx]
        choices = []
        for (v, bs) in bs_list:
            new_bs = uncov_bs & ~bs
            choices.append((popcount(new_bs), v, new_bs))
        choices.sort(key=lambda x: x[0])
        for (new_count, v, new_bs) in choices:
            assignment.append((p, v))
            bnb(idx + 1, new_bs, new_count, assignment)
            assignment.pop()

    timeout_hit = False
    try:
        bnb(0, universe_bs.copy(), popcount(universe_bs), [])
    except TimeoutError:
        timeout_hit = True
        print(">> TIMEOUT — partial result", flush=True)
    except RecursionError:
        print(">> RECURSION ERROR", flush=True)

    print(flush=True)
    print(f"================ R38 RESULT (M={M}) ================", flush=True)
    print(f"Candidates: {len(cands)}, S(M)={S:.4f}", flush=True)
    print(f"Nodes: {nodes[0]:,}, pruned: {pruned[0]:,}", flush=True)
    print(f"Min X found: {best_X[0]} / {interior}", flush=True)
    if best_X[0] == 0:
        print(f"COVER EXISTS AT M={M}.", flush=True)
    elif timeout_hit:
        print(f"PARTIAL: best-known X = {best_X[0]} (not yet proven optimal).", flush=True)
    else:
        print(f"VERDICT: RIGOROUS NEGATIVE AT M={M}. Min X = {best_X[0]}.", flush=True)
    print(f"Time: {time.time()-t0:.1f}s", flush=True)

    out = {"M": M, "n_candidates": len(cands), "S_M": S, "nodes": nodes[0],
           "pruned": pruned[0], "min_X": best_X[0], "interior": interior,
           "best_assignment": best_assignment[0],
           "timeout": timeout_hit,
           "verdict": "COVER_EXISTS" if best_X[0]==0 else ("PARTIAL" if timeout_hit else "RIGOROUS_NEGATIVE"),
           "elapsed_sec": time.time() - t0}
    with open(f"step3_r38_result_M{M}.json", "w") as f:
        json.dump(out, f, indent=2)

if __name__ == "__main__":
    main()
