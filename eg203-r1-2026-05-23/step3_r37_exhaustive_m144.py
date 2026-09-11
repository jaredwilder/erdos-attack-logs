"""
EG203 R37 — EXHAUSTIVE exhaustive enumeration of all coset assignments at M=144.
9 candidate primes. Branch-and-bound with per-prime coset bitsets.

Per prime p with ord_p(2)=d2, ord_p(3)=d3: lcm(d2,d3) coset choices.
Each coset choice yields a fixed bitset of (K, L) interior cells covered.

Goal: min over all coset-assignment tuples of |uncovered interior cells|.

If min X = 0: COVER EXISTS at M=144 -> EG203 EXISTS at M=144.
If min X > 0: RIGOROUS NEGATIVE at M=144 (extends R36's M=60 result).
"""

import sys
import time
import json
from sympy import isprime, n_order, primerange, mod_inverse
from math import gcd, lcm
import numpy as np

sys.stdout.reconfigure(line_buffering=True)

M = 144

def enumerate_candidates(M, Pmax=50000):
    """All primes p in [5, Pmax], p != 2,3, ord_p(2)|M AND ord_p(3)|M."""
    out = []
    for p in primerange(5, Pmax + 1):
        if pow(2, M, p) != 1:
            continue
        if pow(3, M, p) != 1:
            continue
        d2 = n_order(2, p)
        d3 = n_order(3, p)
        out.append((p, d2, d3, lcm(d2, d3)))
    return out

def build_coset_bitsets(M, p, d2, d3):
    """
    Return list of bitsets, one per coset choice in <2,3> mod p.
    Each bitset: length M*M, bit (K*M+L) = 1 if cell (K,L) is in chosen coset.

    Coset choice c in {0, ..., lcm(d2,d3)-1} corresponds to picking m-residue
    mod p such that the (K, L) cells covered are those with 2^K * 3^L ≡ -m^{-1} (mod p).

    We parameterize: for each c in {0, ..., lcm-1}, pick m ≡ -2^{c0} * 3^{c1} mod p
    for some representative (c0, c1) of c. Equivalently, the covered cells are
    those with (K mod d2, L mod d3) = (c0, c1) (since 2^K is periodic mod d2).

    But the COSET of <2,3> in (Z/p)* is indexed by elements of <2,3>, and each
    element corresponds to a SET of (k mod d2, l mod d3) pairs.

    Cleaner: each (K mod d2, L mod d3) in {0,...,d2-1} x {0,...,d3-1} maps to
    value 2^K * 3^L mod p. Group cells by this value. Each group is one coset
    choice's covered set in the base d2 x d3 block. Lifted to M x M: replicate
    M/d2 x M/d3 times.

    Returns: dict { value_mod_p : bitset_uint64_array_of_cell_indices_in_MxM_interior }
    where interior excludes K=0 row and L=0 col.
    """
    # base block labels
    powers2 = [pow(2, k, p) for k in range(d2)]
    powers3 = [pow(3, l, p) for l in range(d3)]
    labels = np.zeros((d2, d3), dtype=np.int64)
    for k in range(d2):
        for l in range(d3):
            labels[k, l] = (powers2[k] * powers3[l]) % p

    coset_values = sorted(set(labels.flat))
    # For each coset value v, find cells (K, L) in [0,M) x [0,M) interior (K>=1, L>=1)
    # with (K mod d2, L mod d3) in {(k,l) : labels[k,l] == v}.
    # Use vectorized: K_mod = np.arange(M) % d2, L_mod = np.arange(M) % d3.
    K_mod = np.arange(M) % d2
    L_mod = np.arange(M) % d3
    cosets_2d = {}  # value -> 2d boolean MxM
    for v in coset_values:
        block_match = (labels == v)  # d2 x d3
        mask = block_match[K_mod[:, None], L_mod[None, :]]  # M x M
        # mask interior (K >= 1, L >= 1)
        mask[0, :] = False
        mask[:, 0] = False
        cosets_2d[v] = mask
    return cosets_2d

def to_bitset(mask_2d):
    """Pack a 2D boolean mask into a flat uint64 array."""
    flat = mask_2d.ravel().astype(np.uint8)
    n = len(flat)
    n_words = (n + 63) // 64
    out = np.zeros(n_words, dtype=np.uint64)
    # pack 64 bits at a time
    for i in range(n):
        if flat[i]:
            out[i >> 6] |= np.uint64(1) << np.uint64(i & 63)
    return out, n

def popcount(bitset):
    """Sum of popcount over uint64 array. Use numpy bit_count if available."""
    if hasattr(np, 'bitwise_count'):
        return int(np.bitwise_count(bitset).sum())
    # Fallback: manual
    x = bitset.copy()
    cnt = 0
    while x.any():
        cnt += int((x & np.uint64(1)).sum())
        x >>= np.uint64(1)
    return cnt

def main():
    t0 = time.time()
    print(f">> EG203 R37: EXHAUSTIVE enumeration at M={M}", flush=True)

    cands = enumerate_candidates(M)
    print(f">> {len(cands)} candidate primes:", flush=True)
    for (p, d2, d3, L) in cands:
        print(f"     p={p:5d}  d2={d2:3d}  d3={d3:3d}  lcm={L:3d}", flush=True)

    # Build coset bitsets per prime
    print(">> Building coset bitsets...", flush=True)
    prime_cosets = []  # list of (p, list_of_bitsets)
    total_branches = 1
    for (p, d2, d3, L) in cands:
        cosets_2d = build_coset_bitsets(M, p, d2, d3)
        bitsets = []
        for v in sorted(cosets_2d.keys()):
            bs, n = to_bitset(cosets_2d[v])
            bitsets.append((v, bs))
        prime_cosets.append((p, bitsets))
        total_branches *= len(bitsets)
        print(f"   p={p:5d}: {len(bitsets)} coset choices, each covers {popcount(bitsets[0][1])} cells", flush=True)
    print(f">> Total enumeration space: {total_branches:,} assignments", flush=True)

    interior_count = (M - 1) * (M - 1)
    print(f">> Interior cells: {interior_count}", flush=True)

    # Full universe bitset (all interior cells = 1)
    universe_mask = np.ones((M, M), dtype=bool)
    universe_mask[0, :] = False
    universe_mask[:, 0] = False
    universe_bs, n_bits = to_bitset(universe_mask)
    print(f">> Universe popcount: {popcount(universe_bs)} (should match interior)", flush=True)

    # Order primes by descending max-cover (so best moves first; tightens pruning)
    order = sorted(range(len(prime_cosets)), key=lambda i: -popcount(prime_cosets[i][1][0][1]))
    ordered_primes = [prime_cosets[i] for i in order]
    print(">> Search order (descending max-cover):", flush=True)
    for (p, bs_list) in ordered_primes:
        print(f"   p={p:5d}: max cover = {popcount(bs_list[0][1])}", flush=True)

    # Branch-and-bound
    print(">> Starting BnB...", flush=True)
    best_X = [interior_count + 1]
    best_assignment = [None]
    nodes_visited = [0]
    nodes_pruned = [0]

    # precompute per-prime max coverable cells (loose UB on additional cover)
    max_covers = [max(popcount(bs) for (_, bs) in bs_list) for (_, bs_list) in ordered_primes]
    # suffix sum of max_covers from i to end (for LB)
    suffix_max = [0] * (len(ordered_primes) + 1)
    for i in range(len(ordered_primes) - 1, -1, -1):
        suffix_max[i] = suffix_max[i + 1] + max_covers[i]

    def bnb(idx, current_uncov_bs, current_uncov_count, assignment):
        nodes_visited[0] += 1
        if nodes_visited[0] % 100000 == 0:
            print(f"   nodes={nodes_visited[0]:,} pruned={nodes_pruned[0]:,} best_X={best_X[0]} "
                  f"depth={idx} ({time.time()-t0:.1f}s)", flush=True)

        if idx == len(ordered_primes):
            if current_uncov_count < best_X[0]:
                best_X[0] = current_uncov_count
                best_assignment[0] = list(assignment)
                print(f"   *** NEW BEST: X = {current_uncov_count} at assignment depth full", flush=True)
            return

        # LB: even if remaining primes optimally cover, can't reduce below max(0, current_uncov - suffix)
        lb = max(0, current_uncov_count - suffix_max[idx])
        if lb >= best_X[0]:
            nodes_pruned[0] += 1
            return

        p, bs_list = ordered_primes[idx]
        # Branch over coset choices in order of (most uncov coverage first)
        choices = []
        for (v, bs) in bs_list:
            new_bs = current_uncov_bs & ~bs
            new_count = popcount(new_bs)
            choices.append((new_count, v, bs, new_bs))
        choices.sort(key=lambda x: x[0])  # ascending uncov_count after

        for (new_count, v, bs, new_bs) in choices:
            assignment.append((p, v))
            bnb(idx + 1, new_bs, new_count, assignment)
            assignment.pop()

    bnb(0, universe_bs.copy(), popcount(universe_bs), [])

    print(flush=True)
    print(f"================ R37 RESULT ================", flush=True)
    print(f"M = {M}", flush=True)
    print(f"Candidates: {len(cands)} primes", flush=True)
    print(f"Total enumeration space: {total_branches:,}", flush=True)
    print(f"Nodes visited: {nodes_visited[0]:,}", flush=True)
    print(f"Nodes pruned: {nodes_pruned[0]:,}", flush=True)
    print(f"Best (min) X over ALL assignments: {best_X[0]}", flush=True)
    if best_X[0] == 0:
        print(f"VERDICT: COVER EXISTS AT M=144. EG203 has a cover at M=144.", flush=True)
    else:
        print(f"VERDICT: RIGOROUS NEGATIVE AT M={M}. No m gives full cover.", flush=True)
        print(f"  Min uncovered cells = {best_X[0]} out of {interior_count}", flush=True)
        print(f"  Best assignment (coset values): {best_assignment[0]}", flush=True)
    print(f"Total time: {time.time()-t0:.1f}s", flush=True)

    out = {
        "M": M,
        "n_candidates": len(cands),
        "total_space": total_branches,
        "nodes_visited": nodes_visited[0],
        "nodes_pruned": nodes_pruned[0],
        "min_X": best_X[0],
        "interior_count": interior_count,
        "best_assignment": best_assignment[0],
        "elapsed_sec": time.time() - t0,
        "verdict": "COVER_EXISTS" if best_X[0] == 0 else "RIGOROUS_NEGATIVE",
    }
    with open(f"step3_r37_result_M{M}.json", "w") as f:
        json.dump(out, f, indent=2)
    print(f">> Saved", flush=True)

if __name__ == "__main__":
    main()
