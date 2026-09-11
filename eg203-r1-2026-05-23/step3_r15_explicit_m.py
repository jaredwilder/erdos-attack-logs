"""
EG203 R15 — explicit m from greedy CRT + primality test of uncovered cells.

For each (p, c) in greedy cover at M=5040: m ≡ -c^{-1} mod p.
CRT-merge to get m mod (prod primes).
For uncovered (k, l) cells in small box [1, K_max]^2, compute 2^k 3^l m + 1
and test primality (Miller-Rabin via sympy.isprime).

If many test prime: m fails EG203 trivially.
If most composite: m is "close to" EG203, suggesting full proof might require
  even more primes for full coverage.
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
K_MAX = 20  # test (k, l) in [1, K_max]^2 = 400 cells
PRIMALITY_THRESHOLD = 200  # bits for fast primality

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
    it = 0
    while uncov.any():
        it += 1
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
        if it > 200:
            break
    return uncov, chosen

def main():
    t0 = time.time()
    print(f">> EG203 R15: explicit m from greedy CRT + primality test", flush=True)
    print(f"   M = {L}, K_max = {K_MAX} (so test (k, l) in [1, {K_MAX}]x[1, {K_MAX}] = {K_MAX**2} cells)", flush=True)

    print(">> Enumerating candidates and running greedy...", flush=True)
    cands = enumerate_candidates(L, L, PMAX)
    print(f"   |candidates| = {len(cands)}", flush=True)
    t1 = time.time()
    uncov, chosen = greedy_cover(L, cands)
    print(f"   greedy: {len(chosen)} primes used, uncov = {int(uncov.sum()):,} cells "
          f"({time.time()-t1:.1f}s)", flush=True)

    print(">> Computing m via CRT...", flush=True)
    # For each (p, c): m ≡ -c^{-1} mod p
    moduli = []
    residues = []
    for entry in chosen:
        p = entry["p"]
        c = entry["c"]
        # need c^{-1} mod p
        c_inv = mod_inverse(int(c), p)
        m_mod_p = (-c_inv) % p
        moduli.append(p)
        residues.append(m_mod_p)
    m, M_lcm = crt(moduli, residues, check=True)
    m = int(m)
    M_lcm = int(M_lcm)
    print(f"   m = {m}  (mod product = {M_lcm})", flush=True)
    print(f"   m has {len(str(m))} digits, M_lcm has {len(str(M_lcm))} digits", flush=True)

    # Verify: for each (p, c), 2^k 3^l m + 1 ≡ 0 mod p whenever (k, l) is in the chosen coset.
    print(">> Verifying greedy cover via m...", flush=True)
    for entry in chosen[:5]:  # first 5 only
        p = entry["p"]
        c = entry["c"]
        # Find a (k, l) in coset c
        labels = base_coset_labels(p, entry["d2"], entry["d3"])
        ks, ls = np.where(labels == c)
        if len(ks) > 0:
            k, l = int(ks[0]), int(ls[0])
            v = (pow(2, k, p) * pow(3, l, p) * (m % p) + 1) % p
            print(f"   p={p}, coset c={c}, (k,l)=({k},{l}): "
                  f"2^k 3^l m + 1 mod p = {v}  (should be 0)", flush=True)

    print(">> Testing primality of 2^k 3^l m + 1 for (k, l) in [1, K_max]^2...", flush=True)
    # Categorize each (k, l) by whether it's in greedy cover or residual.
    results = {"covered_composite": 0, "covered_unverified": 0,
               "residual_prime": 0, "residual_composite": 0,
               "primes_found_in_residual": []}
    t1 = time.time()
    n_tested = 0
    for k in range(1, K_MAX + 1):
        for l in range(1, K_MAX + 1):
            n_tested += 1
            # Is (k, l) covered by greedy?
            covered = False
            for entry in chosen:
                p = entry["p"]
                d2 = entry["d2"]
                d3 = entry["d3"]
                c = entry["c"]
                if (pow(2, k, p) * pow(3, l, p)) % p == c:
                    covered = True
                    break
            # Compute 2^k 3^l m + 1
            value = (1 << k) * (3 ** l) * m + 1
            if covered:
                # check that it's composite (must be, since p | value)
                # we trust the cover; mark as known-composite
                results["covered_composite"] += 1
            else:
                # uncovered: test primality
                if isprime(value):
                    results["residual_prime"] += 1
                    results["primes_found_in_residual"].append({"k": k, "l": l,
                        "value_digits": len(str(value))})
                else:
                    results["residual_composite"] += 1
            if n_tested % 50 == 0:
                print(f"   tested {n_tested}/{K_MAX**2}  ({time.time()-t1:.1f}s)  "
                      f"cov={results['covered_composite']}  "
                      f"res_pr={results['residual_prime']}  "
                      f"res_co={results['residual_composite']}", flush=True)
    print(f"   Done: {n_tested}/{K_MAX**2} cells tested ({time.time()-t1:.1f}s)", flush=True)

    print()
    print("================ R15 RESULT ================", flush=True)
    print(f"M = {L}, K_max = {K_MAX}, total cells tested = {n_tested}", flush=True)
    print(f"Covered by greedy (known composite): {results['covered_composite']}", flush=True)
    print(f"Residual cells:", flush=True)
    print(f"  composite (with non-cover prime factor): {results['residual_composite']}", flush=True)
    print(f"  PRIME (refuting EG203 for this m): {results['residual_prime']}", flush=True)
    if results['residual_prime'] > 0:
        print(f"  Primes found at (k, l):", flush=True)
        for entry in results['primes_found_in_residual'][:20]:
            print(f"    (k={entry['k']}, l={entry['l']}) -> {entry['value_digits']}-digit prime", flush=True)
    residual_total = results['residual_composite'] + results['residual_prime']
    if residual_total > 0:
        prime_rate = results['residual_prime'] / residual_total
        print(f"  residual prime rate: {prime_rate:.4f} ({results['residual_prime']}/{residual_total})", flush=True)
    print()
    if results['residual_prime'] == 0:
        print("VERDICT: EG203 holds for this m in the tested box (no residual primes found).", flush=True)
        print("         (NOT a proof — only tested small box; conjecture is about all (k,l).)", flush=True)
    else:
        print(f"VERDICT: m={m} FAILS EG203 — at least {results['residual_prime']} primes found in residual.", flush=True)
        print("         A different m (or larger cover) is needed.", flush=True)

    out = {
        "M": L, "K_max": K_MAX, "m": str(m), "M_lcm": str(M_lcm),
        "n_candidates": len(cands), "primes_in_greedy": len(chosen),
        "covered_composite": results['covered_composite'],
        "residual_composite": results['residual_composite'],
        "residual_prime": results['residual_prime'],
        "primes_found": results['primes_found_in_residual'],
        "elapsed_sec": time.time() - t0,
    }
    with open("step3_r15_result.json", "w") as f:
        json.dump(out, f, indent=2)
    print(f">> Saved (total {time.time()-t0:.1f}s)", flush=True)

if __name__ == "__main__":
    main()
