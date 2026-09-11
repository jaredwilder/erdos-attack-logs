"""
EG203 R17 — verify the R16 candidate m in extended boxes.

m candidate: greedy assignment at M=5040 with p=5 coset swapped from c=1 to c=3.
Test primality of 2^k 3^l m + 1 for (k, l) in [1, 30]^2.

If 0 primes found: m is a STRONG EG203 candidate (passes 900-cell test).
If primes found: m fails EG203; need higher cover or different m.
"""

import sys
import time
import json
import numpy as np
from sympy import isprime, n_order, primerange, mod_inverse
from sympy.ntheory.modular import crt
from math import gcd, lcm

sys.stdout.reconfigure(line_buffering=True)

L = 5040
PMAX = 200_000
TEST_K_VALUES = [10, 20, 30, 40]  # box sizes to test

def enumerate_candidates(L2, L3, Pmax):
    out = []
    for p in primerange(5, Pmax + 1):
        if pow(2, L2, p) != 1 or pow(3, L3, p) != 1:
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
    while uncov.any():
        best = (None, None, 0)
        for (p, d2, d3) in candidates:
            if p in used:
                continue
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
        labels = base_coset_labels(p_, d2_, d3_)
        block_match = (labels == c_)
        k_mod = np.arange(L) % d2_
        l_mod = np.arange(L) % d3_
        mask = block_match[k_mod[:, None], l_mod[None, :]]
        uncov &= ~mask
        used.add(p_)
        chosen.append({"p": p_, "c": c_, "d2": d2_, "d3": d3_})
    return chosen

def m_from_assignment(assignment):
    moduli = []
    residues = []
    for p, c in assignment.items():
        c_inv = mod_inverse(int(c), p)
        residues.append((-c_inv) % p)
        moduli.append(p)
    m, _ = crt(moduli, residues, check=True)
    return int(m)

def count_primes_in_box(m, K_max):
    n = 0
    pos = []
    for k in range(1, K_max + 1):
        for l in range(1, K_max + 1):
            value = (1 << k) * (3 ** l) * m + 1
            if isprime(value):
                n += 1
                pos.append((k, l))
    return n, pos

def main():
    t0 = time.time()
    print(f">> EG203 R17: verify R16 candidate m in extended boxes", flush=True)
    cands = enumerate_candidates(L, L, PMAX)
    chosen = greedy_cover(L, cands)
    base_assignment = {entry["p"]: entry["c"] for entry in chosen}

    # The R16-discovered swap: p=5, c=1 -> c=3
    swapped_assignment = dict(base_assignment)
    print(f"   baseline p=5 coset = {base_assignment[5]}", flush=True)
    swapped_assignment[5] = 3
    m_cand = m_from_assignment(swapped_assignment)
    print(f"   candidate m has {len(str(m_cand))} digits", flush=True)
    print(f"   m = {m_cand}", flush=True)

    print()
    print(">> Testing primality in progressive boxes:", flush=True)
    rows = []
    for K in TEST_K_VALUES:
        t1 = time.time()
        n_primes, positions = count_primes_in_box(m_cand, K)
        elapsed = time.time() - t1
        rows.append({"K": K, "n_cells": K * K, "n_primes": n_primes, "positions": positions,
                     "elapsed_sec": elapsed})
        print(f"   K_max={K:3d} ({K*K:5d} cells): {n_primes} primes found "
              f"({elapsed:.1f}s)", flush=True)
        if positions:
            print(f"     positions: {positions[:10]}{'...' if len(positions) > 10 else ''}", flush=True)

    print()
    print("================ R17 RESULT ================", flush=True)
    print(f"Candidate m: greedy + swap p=5, c=1 -> c=3", flush=True)
    print(f"m has {len(str(m_cand))} digits", flush=True)
    for r in rows:
        print(f"  [1, {r['K']}]^2 ({r['n_cells']:5d} cells): {r['n_primes']} primes", flush=True)

    total_primes_in_largest_box = rows[-1]["n_primes"]
    if total_primes_in_largest_box == 0:
        print(f"VERDICT: m candidate passes test up to (k, l) in [1, {TEST_K_VALUES[-1]}]^2.", flush=True)
        print("         {} cells all composite. STRONG empirical EG203 candidate.".format(TEST_K_VALUES[-1]**2), flush=True)
        print("         (Still NOT a proof — conjecture is about all (k, l), not bounded box.)", flush=True)
    else:
        print(f"VERDICT: m FAILS EG203 at K={TEST_K_VALUES[-1]}: {total_primes_in_largest_box} primes found.", flush=True)
        print("         Need different m or larger cover.", flush=True)

    out = {
        "m": str(m_cand), "m_digits": len(str(m_cand)),
        "swap": "p=5, c=1 -> c=3",
        "tests": rows,
        "elapsed_sec": time.time() - t0,
    }
    with open("step3_r17_result.json", "w") as f:
        json.dump(out, f, indent=2)
    print(f">> Saved (total {time.time()-t0:.1f}s)", flush=True)

if __name__ == "__main__":
    main()
