"""
EG203 R2 — Step 3 measurement.

Binary: greedy coset-cover on 2D torus interior — finite cover or plateau?

Substrate: Z/L2 × Z/L3 with L2=25200, L3=144, INTERIOR = {(k,l) : k>=1, l>=1}
           (excluding row k=0 and col l=0; those are EDGE-covered by p=2, p=3).
Per prime p (p != 2, 3): each m-residue choice mod p picks ONE COSET of
           ker((k,l) -> 2^k 3^l) in Z/d2 × Z/d3, of size d2*d3 / |<2,3>_p|.
           Lifted to Z/L2 × Z/L3, each coset has size (L2*L3) / |<2,3>_p|.
Greedy: pick (prime, coset) maximizing newly-covered uncovered interior cells.

No sampling. Exact integer arithmetic. Bitset for the 2D torus (3.6M cells).
"""

from sympy import isprime, n_order, mod_inverse
from math import gcd
import numpy as np
import json
import time

L2 = 25200
L3 = 144

def divisors(n):
    ds = []
    i = 1
    while i * i <= n:
        if n % i == 0:
            ds.append(i)
            if i != n // i:
                ds.append(n // i)
        i += 1
    return sorted(ds)

def order_mod(b, p):
    if gcd(b, p) != 1:
        return None
    return n_order(b, p)

def enumerate_candidates(L2, L3, p_bound=200000):
    """All primes p != 2,3 with ord_p(2)|L2 AND ord_p(3)|L3."""
    out = []
    for p in range(5, p_bound + 1):
        if not isprime(p):
            continue
        if p in (2, 3):
            continue
        d2 = order_mod(2, p)
        d3 = order_mod(3, p)
        if d2 is None or d3 is None:
            continue
        if L2 % d2 == 0 and L3 % d3 == 0:
            out.append((p, d2, d3))
    return out

def compute_cosets(p, d2, d3):
    """
    For prime p with d2=ord_p(2), d3=ord_p(3):
    The map phi: Z/d2 × Z/d3 -> (Z/p)^*, (k,l) -> 2^k 3^l mod p.
    Image is <2,3>_p, a subgroup of (Z/p)^*.
    Each coset of ker(phi) corresponds to one image element c = 2^k 3^l.
    Returns: list of (c, [(k_mod_d2, l_mod_d3), ...]) for each c in image.
    """
    # Build phi(k,l) for k in [0,d2), l in [0,d3)
    powers2 = [pow(2, k, p) for k in range(d2)]
    powers3 = [pow(3, l, p) for l in range(d3)]
    cosets = {}  # c -> list of (k, l)
    for k in range(d2):
        for l in range(d3):
            c = (powers2[k] * powers3[l]) % p
            cosets.setdefault(c, []).append((k, l))
    return cosets

def lift_coset_to_full_torus(coset_kl_pairs, d2, d3, L2, L3):
    """
    Given pairs (k,l) in Z/d2 × Z/d3, return all (K, L) in Z/L2 × Z/L3
    with K ≡ k mod d2 AND L ≡ l mod d3.
    Each base pair lifts to (L2/d2) * (L3/d3) = (L2*L3)/(d2*d3) torus pairs.
    Return as a SET of flat indices K*L3 + L for fast set operations.
    """
    indices = []
    for (k, l) in coset_kl_pairs:
        # all K in [0,L2) with K ≡ k mod d2
        Ks = range(k, L2, d2)
        Ls = range(l, L3, d3)
        for K in Ks:
            for L in Ls:
                indices.append(K * L3 + L)
    return indices

def main():
    t0 = time.time()
    print(">> Enumerating candidate primes (p != 2,3, ord_p(2)|L2=25200, ord_p(3)|L3=144)...")
    candidates = enumerate_candidates(L2, L3, p_bound=200000)
    print(f"   Found {len(candidates)} candidates. List:")
    for p, d2, d3 in candidates:
        # |<2,3>_p|
        cosets = compute_cosets(p, d2, d3)
        img_size = len(cosets)
        ker_size = (d2 * d3) // img_size
        torus_cover_per_coset = (L2 * L3) // img_size
        print(f"     p={p:6d}  d2=ord_p(2)={d2:4d}  d3=ord_p(3)={d3:3d}  "
              f"|<2,3>_p|={img_size:5d}  |ker|={ker_size:4d}  "
              f"cells-per-coset={torus_cover_per_coset:8d}")

    print(f">> Total cells in 2D torus: L2*L3 = {L2*L3:,}")
    print(f">> Interior cells (k>=1 AND l>=1): {(L2-1)*(L3-1):,}")

    print(">> Building bitset of covered cells (initially: all interior uncovered)...")
    # bitset: True = uncovered (needs covering), False = covered.
    # Edge cells (k=0 or l=0) marked covered from the start (handled by p=2, p=3).
    uncovered = np.ones(L2 * L3, dtype=bool)
    # Mark row k=0 as covered (col l, k=0)
    for l in range(L3):
        uncovered[0 * L3 + l] = False
    # Mark col l=0 as covered (k, l=0)
    for k in range(L2):
        uncovered[k * L3 + 0] = False
    init_uncovered = int(uncovered.sum())
    print(f"   Initial uncovered (interior) cells: {init_uncovered:,}")

    print(">> Precomputing cosets per candidate prime...")
    prime_cosets = {}  # p -> [(coset_id, indices_in_flat_torus)]
    for p, d2, d3 in candidates:
        cosets = compute_cosets(p, d2, d3)
        prime_cosets[p] = []
        for c, pairs in cosets.items():
            indices = lift_coset_to_full_torus(pairs, d2, d3, L2, L3)
            prime_cosets[p].append((c, np.array(indices, dtype=np.int64)))
    print(f"   Precompute done in {time.time()-t0:.1f}s.")

    print(">> Greedy coset-cover loop on interior...")
    chosen = []
    used_primes = set()
    iteration = 0
    while uncovered.any():
        iteration += 1
        best_p = None
        best_c = None
        best_indices = None
        best_new = 0
        # Iterate primes not yet used
        for p, d2, d3 in candidates:
            if p in used_primes:
                continue
            for (c, indices) in prime_cosets[p]:
                # Count uncovered cells hit by these indices
                hit = int(uncovered[indices].sum())
                if hit > best_new:
                    best_new = hit
                    best_p = p
                    best_c = c
                    best_indices = indices
        if best_new == 0:
            # No further progress possible
            break
        # Mark covered
        uncovered[best_indices] = False
        used_primes.add(best_p)
        chosen.append({"prime": best_p, "coset_c": int(best_c), "new_cells": best_new, "iter": iteration})
        remaining = int(uncovered.sum())
        print(f"   iter {iteration:3d}: p={best_p:6d}  coset c={best_c:6d}  new={best_new:9,d}  remaining={remaining:9,d}")
        if iteration > 1000:
            print("   safety stop at 1000 iterations")
            break

    final_uncovered = int(uncovered.sum())
    print()
    print("================ RESULT ================")
    print(f"Primes used:           {len(chosen)}")
    print(f"Initial uncovered:     {init_uncovered:,}")
    print(f"Final uncovered:       {final_uncovered:,}")
    print(f"Coverage fraction:     {1.0 - final_uncovered/init_uncovered:.6f}")
    print(f"Candidates exhausted?  {len(used_primes)} of {len(candidates)} used")
    if final_uncovered == 0:
        print("VERDICT: FULL 2D INTERIOR COVER ACHIEVED with finite prime set.")
    else:
        print(f"VERDICT: PLATEAU at {final_uncovered:,} uncovered cells.")
        print(f"        (L∞-style residue: {final_uncovered:,} out of initial {init_uncovered:,})")

    out = {
        "L2": L2, "L3": L3,
        "n_candidates": len(candidates),
        "n_primes_used": len(chosen),
        "chosen": chosen,
        "init_uncovered": init_uncovered,
        "final_uncovered": final_uncovered,
        "coverage_fraction": 1.0 - final_uncovered/init_uncovered if init_uncovered > 0 else 1.0,
        "exhausted": len(used_primes) == len(candidates),
        "verdict": "FULL_COVER" if final_uncovered == 0 else "PLATEAU",
        "elapsed_sec": time.time() - t0,
    }
    with open("step3_r2_result.json", "w") as f:
        json.dump(out, f, indent=2)
    print(f">> Saved step3_r2_result.json (elapsed {time.time()-t0:.1f}s)")

if __name__ == "__main__":
    main()
