"""
EG203 R20 — sample-greedy + 1-swap search at M = 12,252,240.

At M = 720720, R18/R19 found m with 0 primes in [1, 30]² but 28 in [1, 100]².
At larger M, density is higher → expect smaller residual → fewer primes.
Test: does the prime count in [1, 50]² shrink as we increase M?

M sequence: 720720 (baseline from R18) → 12252240 (= 720720 * 17).
"""

import sys
import time
import json
import numpy as np
from sympy import isprime, n_order, primerange, mod_inverse
from sympy.ntheory.modular import crt
from math import gcd, lcm

sys.stdout.reconfigure(line_buffering=True)

M = 12_252_240
PMAX = 500_000
SAMPLE_N = 200_000
TEST_K = 50

def enumerate_candidates(M, Pmax):
    out = []
    for p in primerange(5, Pmax + 1):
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
    print(f">> EG203 R20: M={M}, box [1, {TEST_K}]^2, Pmax={PMAX}", flush=True)
    cands = enumerate_candidates(M, PMAX)
    print(f"   |candidates| = {len(cands)}", flush=True)

    rng = np.random.default_rng(seed=20260523)
    base = sample_greedy_assignment(M, cands, SAMPLE_N, rng)
    m_baseline = m_from_assignment(base)
    print(f"   baseline m has {len(str(m_baseline))} digits", flush=True)

    print(f">> baseline [1, {TEST_K}]^2...", flush=True)
    t1 = time.time()
    n_base, pos_base = count_primes_in_box(m_baseline, TEST_K)
    print(f"   baseline: {n_base} primes ({time.time()-t1:.1f}s)", flush=True)
    if pos_base[:5]:
        print(f"     positions: {pos_base[:5]}", flush=True)

    print(f">> 1-swap on smallest 8 primes by lcm...", flush=True)
    cands_by_lcm = sorted(cands, key=lambda x: lcm(x[1], x[2]))
    best = {"m": m_baseline, "primes": n_base, "positions": pos_base, "description": "baseline"}
    n_tested = 0
    t1 = time.time()
    for (p, d2, d3) in cands_by_lcm[:8]:
        labels = base_coset_labels(p, d2, d3)
        unique_c = sorted(set(int(v) for v in labels.ravel()))
        c_orig = base[p]
        for c_alt in unique_c:
            if c_alt == c_orig:
                continue
            n_tested += 1
            assignment = dict(base)
            assignment[p] = c_alt
            m_alt = m_from_assignment(assignment)
            n_primes, positions = count_primes_in_box(m_alt, TEST_K)
            if n_primes < best["primes"]:
                best = {"m": m_alt, "primes": n_primes, "positions": positions,
                        "description": f"swap p={p} c {c_orig}->{c_alt}"}
                print(f"   NEW BEST: {best['description']}  primes={n_primes}  ({time.time()-t1:.1f}s)", flush=True)
    print(f"   tested {n_tested} 1-swap variations ({time.time()-t1:.1f}s)", flush=True)

    print()
    print("================ R20 RESULT ================", flush=True)
    print(f"M = {M}, box = [1, {TEST_K}]^2 = {TEST_K**2} cells", flush=True)
    print(f"|candidates| = {len(cands)}", flush=True)
    print(f"baseline: {n_base} primes", flush=True)
    print(f"best: {best['primes']} primes ({best['description']})", flush=True)
    if best['positions']:
        print(f"  positions of best: {best['positions'][:20]}", flush=True)

    out = {
        "M": M, "test_K": TEST_K, "n_candidates": len(cands),
        "baseline_primes": n_base, "baseline_positions": pos_base,
        "best_primes": best["primes"], "best_description": best["description"],
        "best_positions": best["positions"], "best_m_digits": len(str(best["m"])),
        "elapsed_sec": time.time() - t0,
    }
    with open("step3_r20_result.json", "w") as f:
        json.dump(out, f, indent=2)
    print(f">> Saved (total {time.time()-t0:.1f}s)", flush=True)

if __name__ == "__main__":
    main()
