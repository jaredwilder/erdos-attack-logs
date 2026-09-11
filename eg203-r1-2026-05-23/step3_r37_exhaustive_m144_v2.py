"""
EG203 R37 v2 — TIGHT-LB BnB exhaustive enumeration at M=144.

Key improvement over v1: per interior node, compute TIGHT upper bound on
additional coverage from remaining primes by intersecting each remaining
prime's cosets with current_uncov BITWISE. Loose v1 used static max_covers.
"""

import sys, time, json
from sympy import n_order, primerange
from math import lcm
import numpy as np

sys.stdout.reconfigure(line_buffering=True)
M = 144

def enumerate_candidates(M, Pmax=50000):
    out = []
    for p in primerange(5, Pmax + 1):
        if pow(2, M, p) != 1 or pow(3, M, p) != 1:
            continue
        d2 = n_order(2, p); d3 = n_order(3, p)
        out.append((p, d2, d3, lcm(d2, d3)))
    return out

def build_coset_bitsets(M, p, d2, d3):
    """Return list of (value, bitset_uint64_array). Interior only (K>=1, L>=1)."""
    powers2 = np.array([pow(2, k, p) for k in range(d2)], dtype=np.int64)
    powers3 = np.array([pow(3, l, p) for l in range(d3)], dtype=np.int64)
    labels = (powers2[:, None] * powers3[None, :]) % p
    K_mod = np.arange(M) % d2
    L_mod = np.arange(M) % d3
    coset_vals = sorted(set(labels.flat))
    result = []
    for v in coset_vals:
        block_match = (labels == v)
        mask = block_match[K_mod[:, None], L_mod[None, :]].copy()
        mask[0, :] = False
        mask[:, 0] = False
        # pack to uint64 bitset
        flat = np.ascontiguousarray(mask).ravel()
        n_bits = len(flat)
        n_words = (n_bits + 63) // 64
        bs = np.packbits(flat, bitorder='little').view(np.uint64)
        # packbits with little may need padding; ensure correct size
        bs_full = np.zeros(n_words, dtype=np.uint64)
        bs_full[:len(bs)] = bs
        result.append((int(v), bs_full))
    return result

def popcount(bs):
    return int(np.bitwise_count(bs).sum())

def main():
    t0 = time.time()
    print(f">> EG203 R37 v2: TIGHT-LB BnB at M={M}", flush=True)

    cands = enumerate_candidates(M)
    print(f">> {len(cands)} candidates: {[c[0] for c in cands]}", flush=True)

    prime_cosets = []
    for (p, d2, d3, L) in cands:
        bs_list = build_coset_bitsets(M, p, d2, d3)
        prime_cosets.append((p, bs_list))
        print(f"   p={p:5d} ({len(bs_list)} cosets, each covers {popcount(bs_list[0][1])})", flush=True)

    interior = (M - 1) * (M - 1)
    universe_mask = np.ones((M, M), dtype=bool)
    universe_mask[0, :] = False
    universe_mask[:, 0] = False
    flat = np.ascontiguousarray(universe_mask).ravel()
    n_bits = len(flat); n_words = (n_bits + 63) // 64
    bs = np.packbits(flat, bitorder='little').view(np.uint64)
    universe_bs = np.zeros(n_words, dtype=np.uint64)
    universe_bs[:len(bs)] = bs
    print(f">> Universe interior: {popcount(universe_bs)} (expect {interior})", flush=True)

    # Order primes by descending max-cover for good initial branching
    order = sorted(range(len(prime_cosets)), key=lambda i: -popcount(prime_cosets[i][1][0][1]))
    ordered = [prime_cosets[i] for i in order]
    print(">> Order:", [(p, len(bs_list)) for (p, bs_list) in ordered], flush=True)

    best_X = [interior + 1]
    best_assignment = [None]
    nodes = [0]
    pruned = [0]
    log_every = 50000

    def bnb(idx, uncov_bs, uncov_count, assignment):
        nodes[0] += 1
        if nodes[0] % log_every == 0:
            print(f"   nodes={nodes[0]:,} pruned={pruned[0]:,} best_X={best_X[0]} "
                  f"depth={idx} ({time.time()-t0:.1f}s)", flush=True)

        if idx == len(ordered):
            if uncov_count < best_X[0]:
                best_X[0] = uncov_count
                best_assignment[0] = list(assignment)
                print(f"   *** NEW BEST: X = {uncov_count}", flush=True)
            return

        # TIGHT LB: for each remaining prime, max popcount over its cosets intersected with uncov_bs
        tight_upper = 0
        for j in range(idx, len(ordered)):
            _, bs_list_j = ordered[j]
            mx = 0
            for (_v, bs_j) in bs_list_j:
                pc = popcount(bs_j & uncov_bs)
                if pc > mx:
                    mx = pc
            tight_upper += mx
        lb = max(0, uncov_count - tight_upper)
        if lb >= best_X[0]:
            pruned[0] += 1
            return

        # Branch this prime in order of new_uncov_count ascending
        p, bs_list = ordered[idx]
        choices = []
        for (v, bs) in bs_list:
            new_bs = uncov_bs & ~bs
            new_count = popcount(new_bs)
            choices.append((new_count, v, new_bs))
        choices.sort(key=lambda x: x[0])

        for (new_count, v, new_bs) in choices:
            assignment.append((p, v))
            bnb(idx + 1, new_bs, new_count, assignment)
            assignment.pop()

    bnb(0, universe_bs.copy(), popcount(universe_bs), [])

    print(flush=True)
    print(f"================ R37 v2 RESULT ================", flush=True)
    print(f"M = {M}, candidates = {len(cands)}", flush=True)
    print(f"Nodes visited: {nodes[0]:,}", flush=True)
    print(f"Nodes pruned: {pruned[0]:,}", flush=True)
    print(f"Min X over ALL assignments: {best_X[0]}", flush=True)
    if best_X[0] == 0:
        print(f"VERDICT: COVER EXISTS AT M={M}. EG203 settled positively at this M.", flush=True)
    else:
        print(f"VERDICT: RIGOROUS NEGATIVE AT M={M}. Min uncovered = {best_X[0]} / {interior}.", flush=True)
    print(f"Time: {time.time()-t0:.1f}s", flush=True)

    out = {"M": M, "n_candidates": len(cands), "nodes": nodes[0], "pruned": pruned[0],
           "min_X": best_X[0], "interior": interior,
           "best_assignment": best_assignment[0],
           "verdict": "COVER_EXISTS" if best_X[0] == 0 else "RIGOROUS_NEGATIVE",
           "elapsed_sec": time.time() - t0}
    with open(f"step3_r37_v2_result_M{M}.json", "w") as f:
        json.dump(out, f, indent=2)

if __name__ == "__main__":
    main()
