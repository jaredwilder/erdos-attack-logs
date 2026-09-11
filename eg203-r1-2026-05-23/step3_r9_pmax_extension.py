"""
EG203 R9 — does S(M, P_max) significantly grow as P_max extends?

For each M in {144, 720, 5040, 25200} and P_max in {200K, 1M, 5M}, count
the candidate primes and the density-sum S. Identify if extra primes
materially shift S, signaling Pappalardi-Murty-style enhancement
of effective density at finite M.

Efficient enumeration: skip n_order computation for primes that fail the
quick filter pow(2, M, p) != 1 OR pow(3, M, p) != 1. Only compute orders
for primes that pass.
"""

import sys
import time
import json
from sympy import isprime, n_order, primerange
from math import gcd, lcm
import numpy as np

sys.stdout.reconfigure(line_buffering=True)

def fast_S_at(M, Pmax, log_every=None):
    """Compute S(M, Pmax) = sum 1/lcm(ord_p(2), ord_p(3)) for p<=Pmax, p!=2,3, both orders | M."""
    S = 0.0
    n_cand = 0
    primes_found = []
    t0 = time.time()
    for p in primerange(5, Pmax + 1):
        if pow(2, M, p) != 1:
            continue
        if pow(3, M, p) != 1:
            continue
        d2 = n_order(2, p)
        d3 = n_order(3, p)
        L = lcm(d2, d3)
        S += 1.0 / L
        n_cand += 1
        primes_found.append((p, d2, d3, L))
        if log_every and n_cand % log_every == 0:
            print(f"   [M={M}, Pmax={Pmax}]: {n_cand} primes so far, S={S:.6f}, "
                  f"latest p={p} (lcm={L})  ({time.time()-t0:.1f}s)", flush=True)
    return S, n_cand, primes_found, time.time() - t0

def main():
    t0 = time.time()
    print(">> EG203 R9: P_max extension test", flush=True)
    print()

    rows = []
    for M in [144, 720, 5040, 25200]:
        for Pmax in [200_000, 1_000_000, 5_000_000]:
            print(f">> M={M}, Pmax={Pmax}", flush=True)
            S, n, primes, elapsed = fast_S_at(M, Pmax, log_every=20)
            row = {"M": M, "Pmax": Pmax, "S": S, "n_candidates": n,
                   "largest_prime": primes[-1][0] if primes else 0,
                   "elapsed_sec": elapsed}
            print(f"   --> S(M={M}, Pmax={Pmax}) = {S:.6f}, "
                  f"{n} primes, largest p = {row['largest_prime']}, {elapsed:.1f}s", flush=True)
            rows.append(row)
            print(flush=True)

    print()
    print("================ R9 SUMMARY ================", flush=True)
    print(f"{'M':>8} {'Pmax':>10} {'n_cand':>8} {'largest_p':>12} {'S(M,Pmax)':>12}", flush=True)
    for r in rows:
        print(f"{r['M']:>8} {r['Pmax']:>10} {r['n_candidates']:>8d} "
              f"{r['largest_prime']:>12d} {r['S']:>12.6f}", flush=True)

    # Delta analysis
    print()
    print("Delta from Pmax=200K to Pmax=5M:", flush=True)
    by_M = {}
    for r in rows:
        by_M.setdefault(r['M'], {})[r['Pmax']] = r
    for M, dat in by_M.items():
        s200 = dat[200_000]['S']
        s5M = dat[5_000_000]['S']
        dS = s5M - s200
        print(f"  M={M:>6}: S(200K)={s200:.4f}  S(5M)={s5M:.4f}  dS={dS:+.4f}", flush=True)

    out = {"rows": rows, "elapsed_sec": time.time() - t0}
    with open("step3_r9_result.json", "w") as f:
        json.dump(out, f, indent=2)
    print(f">> Saved (total {time.time()-t0:.1f}s)", flush=True)

if __name__ == "__main__":
    main()
