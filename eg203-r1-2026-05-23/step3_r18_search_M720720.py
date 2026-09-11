"""
EG203 R18 — search for m at M=720720 with 0 primes in [1, 30]^2.

Combine:
  - Larger M (=720720): 99 candidate primes vs 31 at M=5040.
  - Sample-greedy coset assignment (since full torus too large).
  - Multi-swap (1-swap and 2-swap) over the smallest primes.

Goal: find m with 0 primes in [1, 30]^2 (900 cells, values up to ~6^30 * m ~ 10^195).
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
TEST_K = 30  # box size for primality test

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
    """Sample-based greedy assignment of cosets. Returns dict p -> c."""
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
    print(f">> EG203 R18: m search at M={M}, box [1, {TEST_K}]^2", flush=True)
    print(">> Enumerating candidates...", flush=True)
    cands = enumerate_candidates(M, M, PMAX)
    print(f"   |candidates| = {len(cands)}", flush=True)

    print(">> Sample-greedy assignment...", flush=True)
    rng = np.random.default_rng(seed=20260523)
    t1 = time.time()
    base_assignment = sample_greedy_assignment(M, cands, SAMPLE_N, rng)
    print(f"   assigned {len(base_assignment)} primes ({time.time()-t1:.1f}s)", flush=True)

    m_baseline = m_from_assignment(base_assignment)
    print(f"   baseline m has {len(str(m_baseline))} digits", flush=True)

    print(f">> Testing baseline primality in [1, {TEST_K}]^2...", flush=True)
    t1 = time.time()
    n_base, pos_base = count_primes_in_box(m_baseline, TEST_K)
    print(f"   baseline: {n_base} primes in {TEST_K**2} cells ({time.time()-t1:.1f}s)", flush=True)
    if pos_base[:10]:
        print(f"     first 10 prime positions: {pos_base[:10]}", flush=True)

    print(f">> 1-swap search over SMALLEST primes (lowest lcm)...", flush=True)
    # Sort candidates by lcm
    cands_by_lcm = sorted(cands, key=lambda x: lcm(x[1], x[2]))
    # Try swaps on the K smallest-lcm primes
    K_SWAP = 10
    best = {"m": m_baseline, "primes": n_base, "positions": pos_base, "description": "baseline"}
    n_tested = 0
    t1 = time.time()
    for (p, d2, d3) in cands_by_lcm[:K_SWAP]:
        labels = base_coset_labels(p, d2, d3)
        unique_c = sorted(set(int(v) for v in labels.ravel()))
        c_orig = base_assignment[p]
        for c_alt in unique_c:
            if c_alt == c_orig:
                continue
            n_tested += 1
            assignment = dict(base_assignment)
            assignment[p] = c_alt
            m_alt = m_from_assignment(assignment)
            n_primes, positions = count_primes_in_box(m_alt, TEST_K)
            if n_primes < best["primes"]:
                best = {"m": m_alt, "primes": n_primes, "positions": positions,
                        "description": f"swap p={p} c {c_orig}->{c_alt}"}
                print(f"   NEW BEST: {best['description']}  primes={n_primes}  ({time.time()-t1:.1f}s)", flush=True)

    print(f"   tested {n_tested} 1-swap variations ({time.time()-t1:.1f}s)", flush=True)

    print()
    print("================ R18 RESULT ================", flush=True)
    print(f"M = {M}, |candidates| = {len(cands)}, box = [1, {TEST_K}]^2 = {TEST_K**2} cells", flush=True)
    print(f"baseline (sample-greedy): {n_base} primes", flush=True)
    print(f"best after 1-swap search: {best['primes']} primes ({best['description']})", flush=True)
    if best['positions']:
        print(f"prime positions: {best['positions']}", flush=True)
    else:
        print(f"ZERO PRIMES — m candidate passes {TEST_K**2}-cell test!", flush=True)

    out = {
        "M": M, "test_K": TEST_K, "n_candidates": len(cands),
        "sample_N": SAMPLE_N,
        "baseline_primes": n_base, "baseline_positions": pos_base,
        "best_primes": best["primes"], "best_description": best["description"],
        "best_positions": best["positions"], "best_m_digits": len(str(best["m"])),
        "elapsed_sec": time.time() - t0,
    }
    with open("step3_r18_result.json", "w") as f:
        json.dump(out, f, indent=2)
    print(f">> Saved (total {time.time()-t0:.1f}s)", flush=True)

if __name__ == "__main__":
    main()
