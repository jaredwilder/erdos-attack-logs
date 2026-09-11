"""
EG203 R24 — 2-swap m-search at M=720720.

Starting from R18 sample-greedy baseline at M=720720, try all 2-swap variations
over the SMALLEST 5 primes by lcm. For each, count primes in [1, 50]^2.

If 0-prime candidate found: extend test to [1, 100]^2.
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
TEST_K = 50
SMALL_PRIMES_TO_SWAP = 5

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
    print(f">> EG203 R24: 2-swap m-search at M={M}", flush=True)
    cands = enumerate_candidates(M, M, PMAX)
    print(f"   |candidates| = {len(cands)}", flush=True)

    rng = np.random.default_rng(seed=20260523)
    base = sample_greedy_assignment(M, cands, SAMPLE_N, rng)
    print(f"   baseline established with {len(base)} primes", flush=True)

    m_baseline = m_from_assignment(base)
    print(f"   baseline m has {len(str(m_baseline))} digits", flush=True)
    n_base, pos_base = count_primes_in_box(m_baseline, TEST_K)
    print(f"   baseline primes in [1, {TEST_K}]^2: {n_base}", flush=True)
    print(f"     positions: {pos_base}", flush=True)

    print(f">> 2-swap on smallest {SMALL_PRIMES_TO_SWAP} primes by lcm...", flush=True)
    cands_by_lcm = sorted(cands, key=lambda x: lcm(x[1], x[2]))
    swap_primes = cands_by_lcm[:SMALL_PRIMES_TO_SWAP]
    print(f"   swap primes: {[(p, lcm(d2, d3)) for (p, d2, d3) in swap_primes]}", flush=True)

    # enumerate cosets per swap prime
    coset_options = []
    for (p, d2, d3) in swap_primes:
        labels = base_coset_labels(p, d2, d3)
        unique_c = sorted(set(int(v) for v in labels.ravel()))
        coset_options.append([(p, c) for c in unique_c])
    print(f"   coset counts: {[len(co) for co in coset_options]}", flush=True)

    # 2-swap: choose 2 of the SMALL_PRIMES_TO_SWAP primes, vary their cosets.
    # Total 2-swap combinations: C(5,2) * prod (lcm_i - 1) * prod (lcm_j - 1) for each pair.
    # Let's enumerate.
    best = {"m": m_baseline, "primes": n_base, "positions": pos_base, "description": "baseline"}
    n_tested = 0
    t1 = time.time()
    from itertools import combinations as combs, product as iprod
    n_swap = SMALL_PRIMES_TO_SWAP
    for pair_idx in combs(range(n_swap), 2):
        i, j = pair_idx
        opt_i = coset_options[i]
        opt_j = coset_options[j]
        p_i = opt_i[0][0]
        p_j = opt_j[0][0]
        c_orig_i = base[p_i]
        c_orig_j = base[p_j]
        for (_, c_alt_i), (_, c_alt_j) in iprod(opt_i, opt_j):
            if c_alt_i == c_orig_i and c_alt_j == c_orig_j:
                continue
            n_tested += 1
            assignment = dict(base)
            assignment[p_i] = c_alt_i
            assignment[p_j] = c_alt_j
            m_alt = m_from_assignment(assignment)
            n_primes, positions = count_primes_in_box(m_alt, TEST_K)
            if n_primes < best["primes"]:
                best = {"m": m_alt, "primes": n_primes, "positions": positions,
                        "description": f"swap p={p_i} c={c_orig_i}->{c_alt_i}, p={p_j} c={c_orig_j}->{c_alt_j}"}
                print(f"   NEW BEST [{n_tested}]: {best['description']}  primes={n_primes}  ({time.time()-t1:.1f}s)", flush=True)
            if n_tested % 50 == 0:
                print(f"   tested {n_tested}  best={best['primes']}  ({time.time()-t1:.1f}s)", flush=True)
            if best["primes"] == 0:
                # Verify at larger box [1, 100]^2
                print(f"   ZERO PRIMES at [1, {TEST_K}]^2! Verifying at larger boxes...", flush=True)
                for K_ext in [75, 100]:
                    n_ext, pos_ext = count_primes_in_box(best["m"], K_ext)
                    print(f"     [1, {K_ext}]^2 ({K_ext**2} cells): {n_ext} primes", flush=True)
                    if pos_ext[:5]:
                        print(f"       positions: {pos_ext[:5]}", flush=True)
                break  # found 0; stop searching
        if best["primes"] == 0:
            break

    print()
    print("================ R24 RESULT ================", flush=True)
    print(f"M = {M}, swap primes (smallest by lcm): {[p for (p, _, _) in swap_primes]}", flush=True)
    print(f"n_tested = {n_tested}", flush=True)
    print(f"baseline primes in [1, {TEST_K}]^2: {n_base}", flush=True)
    print(f"best primes in [1, {TEST_K}]^2: {best['primes']} ({best['description']})", flush=True)
    if best['positions']:
        print(f"  positions: {best['positions']}", flush=True)

    out = {
        "M": M, "test_K": TEST_K,
        "swap_primes": [p for (p, _, _) in swap_primes],
        "baseline_primes": n_base, "baseline_positions": pos_base,
        "best_primes": best["primes"], "best_description": best["description"],
        "best_positions": best["positions"],
        "n_tested": n_tested,
        "elapsed_sec": time.time() - t0,
    }
    with open("step3_r24_result.json", "w") as f:
        json.dump(out, f, indent=2)
    print(f">> Saved (total {time.time()-t0:.1f}s)", flush=True)

if __name__ == "__main__":
    main()
