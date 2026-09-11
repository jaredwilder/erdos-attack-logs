"""
EG203 R16 — coset-variation search for low-prime m.

Starting from greedy's CRT-m at M=5040 (31 primes), test each 1-prime-swap
variation: pick an alternative coset for prime p_i, recompute m, count primes
in box [1, K_max]^2.

Goal: find an m with strictly fewer primes than greedy's baseline.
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
K_MAX = 10  # smaller box for faster search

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

def count_primes_in_box(m, K_max):
    """Count primes of form 2^k 3^l m + 1 for (k, l) in [1, K_max]^2."""
    count = 0
    positions = []
    for k in range(1, K_max + 1):
        for l in range(1, K_max + 1):
            value = (1 << k) * (3 ** l) * m + 1
            if isprime(value):
                count += 1
                positions.append((k, l))
    return count, positions

def m_from_assignment(assignment):
    """Given dict p -> c, return m via CRT."""
    moduli = []
    residues = []
    for p, c in assignment.items():
        c_inv = mod_inverse(int(c), p)
        residues.append((-c_inv) % p)
        moduli.append(p)
    m, _ = crt(moduli, residues, check=True)
    return int(m)

def main():
    t0 = time.time()
    print(f">> EG203 R16: 1-swap search for low-prime m at M={L}, box [1, {K_MAX}]^2", flush=True)
    cands = enumerate_candidates(L, L, PMAX)
    print(f"   |candidates| = {len(cands)}", flush=True)
    chosen = greedy_cover(L, cands)
    print(f"   greedy used {len(chosen)} primes", flush=True)

    # Baseline: greedy assignment
    base_assignment = {entry["p"]: entry["c"] for entry in chosen}
    m_baseline = m_from_assignment(base_assignment)
    print(f"   baseline m has {len(str(m_baseline))} digits", flush=True)
    baseline_primes, baseline_positions = count_primes_in_box(m_baseline, K_MAX)
    print(f"   baseline: {baseline_primes} primes in [1, {K_MAX}]^2", flush=True)
    if baseline_positions:
        print(f"     positions: {baseline_positions}", flush=True)

    # 1-swap variations
    print(f"\n>> Testing 1-swap variations...", flush=True)
    best = {"m": m_baseline, "primes": baseline_primes, "positions": baseline_positions,
            "description": "baseline-greedy"}
    n_tested = 0
    t1 = time.time()
    for entry in chosen:
        p = entry["p"]
        d2 = entry["d2"]
        d3 = entry["d3"]
        c_orig = entry["c"]
        labels = base_coset_labels(p, d2, d3)
        unique_c = sorted(set(int(v) for v in labels.ravel()))
        for c_alt in unique_c:
            if c_alt == c_orig:
                continue
            n_tested += 1
            # alternative assignment
            assignment = dict(base_assignment)
            assignment[p] = c_alt
            m_alt = m_from_assignment(assignment)
            n_primes, positions = count_primes_in_box(m_alt, K_MAX)
            if n_primes < best["primes"]:
                best = {"m": m_alt, "primes": n_primes, "positions": positions,
                        "description": f"swap p={p} c {c_orig}->{c_alt}"}
                print(f"   NEW BEST: swap p={p} c={c_orig}->{c_alt}  primes={n_primes}  ({time.time()-t1:.1f}s)", flush=True)
            if n_tested % 30 == 0:
                print(f"   tested {n_tested} variations, best so far: {best['primes']} primes  ({time.time()-t1:.1f}s)", flush=True)

    print()
    print("================ R16 RESULT ================", flush=True)
    print(f"variations tested: {n_tested}", flush=True)
    print(f"baseline: {baseline_primes} primes", flush=True)
    print(f"best: {best['primes']} primes ({best['description']})", flush=True)
    print(f"primes in baseline at: {baseline_positions}", flush=True)
    print(f"primes in best at: {best['positions']}", flush=True)

    out = {
        "M": L, "K_max": K_MAX,
        "baseline_primes": baseline_primes,
        "baseline_positions": baseline_positions,
        "baseline_m_digits": len(str(m_baseline)),
        "n_variations_tested": n_tested,
        "best_primes": best["primes"],
        "best_description": best["description"],
        "best_positions": best["positions"],
        "elapsed_sec": time.time() - t0,
    }
    with open("step3_r16_result.json", "w") as f:
        json.dump(out, f, indent=2)
    print(f">> Saved (total {time.time()-t0:.1f}s)", flush=True)

if __name__ == "__main__":
    main()
