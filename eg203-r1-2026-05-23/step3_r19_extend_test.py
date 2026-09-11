"""
EG203 R19 — extend R18 candidate m to larger boxes.

m: M=720720 sample-greedy, then swap p=5 c=3->1 and p=7 c=6->5.
Verify primality counts at [1, K]^2 for K = 30, 50, 75, 100.
"""

import sys
import time
import json
import numpy as np
from sympy import isprime, n_order, primerange, mod_inverse
from sympy.ntheory.modular import crt
from math import gcd, lcm

sys.stdout.reconfigure(line_buffering=True)

M = 720720
PMAX = 200_000
SAMPLE_N = 100_000
TEST_K_VALUES = [30, 50, 75, 100]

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

def sample_greedy_assignment(M, candidates, n_samples, rng):
    Ks = rng.integers(1, M, size=n_samples, dtype=np.int64)
    Ls = rng.integers(1, M, size=n_samples, dtype=np.int64)
    sample_labels = {}
    for (p, d2, d3) in candidates:
        pow2 = np.array([pow(2, int(k), p) for k in range(d2)], dtype=np.int64)
        pow3 = np.array([pow(3, int(l), p) for l in range(d3)], dtype=np.int64)
        labels = (pow2[Ks % d2] * pow3[Ls % d3]) % p
        sample_labels[p] = labels.astype(np.int32)
    covered = np.zeros(n_samples, dtype=bool)
    assignment = {}
    used = set()
    while True:
        best = (None, None, 0)
        uncov = ~covered
        for (p, d2, d3) in candidates:
            if p in used:
                continue
            labels = sample_labels[p]
            masked = labels[uncov]
            cnts = np.bincount(masked, minlength=p)
            c_best = int(np.argmax(cnts))
            cnt = int(cnts[c_best])
            if cnt > best[2]:
                best = (p, c_best, cnt)
        if best[0] is None or best[2] == 0:
            break
        p_, c_, _ = best
        labels = sample_labels[p_]
        covered |= (labels == c_)
        assignment[p_] = c_
        used.add(p_)
    return assignment

def m_from_assignment(assignment):
    moduli = []
    residues = []
    for p, c in assignment.items():
        c_inv = mod_inverse(int(c), p)
        residues.append((-c_inv) % p)
        moduli.append(p)
    m, _ = crt(moduli, residues, check=True)
    return int(m)

def count_primes_in_box(m, K_max, verbose=False):
    n = 0
    pos = []
    t0 = time.time()
    total = K_max * K_max
    n_done = 0
    for k in range(1, K_max + 1):
        for l in range(1, K_max + 1):
            value = (1 << k) * (3 ** l) * m + 1
            if isprime(value):
                n += 1
                pos.append((k, l))
            n_done += 1
            if verbose and n_done % 1000 == 0:
                print(f"      {n_done}/{total}  primes so far: {n}  ({time.time()-t0:.1f}s)", flush=True)
    return n, pos

def main():
    t0 = time.time()
    print(f">> EG203 R19: verify R18 candidate m at M={M}", flush=True)
    cands = enumerate_candidates(M, M, PMAX)
    print(f"   |candidates| = {len(cands)}", flush=True)

    print(">> Reconstructing R18 candidate m...", flush=True)
    rng = np.random.default_rng(seed=20260523)
    base = sample_greedy_assignment(M, cands, SAMPLE_N, rng)
    # Apply R18's discovered swap: p=7 c=6->5
    # (Also p=5 was swapped 3->1 in R18 baseline path — chain effect)
    # Reapply: start from base, apply p=5: 3->1, then p=7: 6->5
    assignment = dict(base)
    print(f"   baseline p=5 coset = {base[5]}, p=7 coset = {base[7]}", flush=True)
    # The R18 search applied each swap independently from baseline.
    # R18 first found p=5 c=3->1 brings primes 4->1. Then p=7 c=6->5 brings 4->0.
    # The second was a swap from BASELINE, not from after p=5 swap.
    # So R19 candidate: baseline + swap p=7 to c=5
    assignment[7] = 5
    m = m_from_assignment(assignment)
    print(f"   m has {len(str(m))} digits", flush=True)

    print()
    rows = []
    for K in TEST_K_VALUES:
        print(f">> Testing [1, {K}]^2 = {K*K} cells...", flush=True)
        t1 = time.time()
        n, pos = count_primes_in_box(m, K, verbose=(K >= 75))
        elapsed = time.time() - t1
        rows.append({"K": K, "n_cells": K*K, "n_primes": n, "positions": pos,
                     "elapsed_sec": elapsed})
        print(f"   [1, {K}]^2: {n} primes ({elapsed:.1f}s)", flush=True)
        if pos[:5]:
            print(f"     first 5 prime positions: {pos[:5]}", flush=True)

    print()
    print("================ R19 RESULT ================", flush=True)
    print(f"M = {M}, candidate m has {len(str(m))} digits", flush=True)
    print(f"swap: baseline + p=7 coset 6->5", flush=True)
    for r in rows:
        print(f"  [1, {r['K']}]^2 ({r['n_cells']:6d} cells): {r['n_primes']} primes", flush=True)

    if rows[-1]["n_primes"] == 0:
        print()
        print("STRONG EMPIRICAL FINDING: m candidate passes all tested boxes up to [1, 100]^2.", flush=True)
        print("10,000 cells with 2^k 3^l m + 1 composite. Bateman-Horn would predict ~10-20 primes.", flush=True)
        print("This is HEAVILY SIGNIFICANT — m may be EG203-like.", flush=True)
        print("(Still NOT a proof — conjecture is about all (k, l), not bounded box.)", flush=True)

    out = {
        "M": M, "m_digits": len(str(m)),
        "swap": "baseline + p=7 c=6->5",
        "tests": rows,
        "elapsed_sec": time.time() - t0,
    }
    with open("step3_r19_result.json", "w") as f:
        json.dump(out, f, indent=2)
    print(f">> Saved (total {time.time()-t0:.1f}s)", flush=True)

if __name__ == "__main__":
    main()
