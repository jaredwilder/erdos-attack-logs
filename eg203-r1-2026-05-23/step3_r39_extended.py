"""
EG203 R39 — extended density theorem with M_max=100000 + exception identification.

Same theorem as R38: X*(M) >= (M-1)^2 - M^2 * S(M).

This run:
  1. Computes S(M) for M in [4, 100000].
  2. Identifies ALL M where density bound fails (S(M) > 1 - 2/M).
  3. Characterizes the exception set: which M, what S, what divisor structure.
"""

import sys, time, json
from sympy import n_order, primerange
from math import lcm, gcd, log
import numpy as np

sys.stdout.reconfigure(line_buffering=True)

M_MAX = 100000
PMAX = 500000  # extend prime pool

def main():
    t0 = time.time()
    print(f">> R39: extended density theorem, M in [4, {M_MAX:,}], Pmax={PMAX:,}", flush=True)

    print(">> Building universal prime pool...", flush=True)
    primes_and_orders = []
    n_processed = 0
    for p in primerange(5, PMAX + 1):
        n_processed += 1
        if n_processed % 10000 == 0:
            print(f"   processed {n_processed} primes ({time.time()-t0:.1f}s), pool={len(primes_and_orders)}", flush=True)
        try:
            d2 = n_order(2, p)
        except Exception:
            continue
        try:
            d3 = n_order(3, p)
        except Exception:
            continue
        if d2 > M_MAX or d3 > M_MAX:
            continue
        primes_and_orders.append((p, d2, d3, lcm(d2, d3)))
    print(f">> Pool size: {len(primes_and_orders)} primes after pool build", flush=True)

    print(">> Computing S(M) for M in [4, M_MAX]...", flush=True)
    S_array = np.zeros(M_MAX + 1, dtype=np.float64)
    for i, (p, d2, d3, L) in enumerate(primes_and_orders):
        # Each prime contributes 1/L to S(M) for all M divisible by both d2 and d3, i.e., M divisible by lcm(d2, d3) = L.
        for M in range(L, M_MAX + 1, L):
            if M % d2 == 0 and M % d3 == 0:  # always true since L = lcm(d2, d3)
                S_array[M] += 1.0 / L
        if i % 200 == 0:
            print(f"   added {i+1}/{len(primes_and_orders)} primes' contributions ({time.time()-t0:.1f}s)", flush=True)

    print(">> Identifying exceptions (S(M) > 1 - 2/M)...", flush=True)
    M_array = np.arange(M_MAX + 1)
    bound_threshold = 1.0 - 2.0 / np.maximum(M_array, 1)
    exceptions = [int(M) for M in range(4, M_MAX + 1) if S_array[M] > bound_threshold[M]]
    n_proven = (M_MAX - 4 + 1) - len(exceptions)
    print(f">> {len(exceptions)} exception M in [4, {M_MAX}]. Proven negative: {n_proven}", flush=True)
    print(flush=True)
    print(">> All exception M values:", flush=True)
    for M in exceptions:
        # divisor info: number of divisors of M
        n_divs = sum(1 for d in range(1, int(M**0.5)+1) if M % d == 0)
        n_divs = n_divs * 2 - (1 if int(M**0.5)**2 == M else 0)
        print(f"   M={M:7d}  S={S_array[M]:.4f}  n_divisors(M)={n_divs:3d}", flush=True)

    print(flush=True)
    # Density of exceptions
    if exceptions:
        gaps = [exceptions[i+1] - exceptions[i] for i in range(len(exceptions) - 1)]
        avg_gap = sum(gaps) / len(gaps) if gaps else 0
        print(f">> Avg gap between exceptions: {avg_gap:.0f}", flush=True)

    # Largest M with rigorous negative
    last_proven = max(M for M in range(4, M_MAX + 1) if M not in exceptions)
    print(f">> Largest M with rigorous negative: M = {last_proven}", flush=True)

    out = {"M_max": M_MAX, "Pmax": PMAX,
           "n_universal_candidates": len(primes_and_orders),
           "exceptions": exceptions,
           "n_exceptions": len(exceptions),
           "n_proven_negative": n_proven,
           "max_M_proven": last_proven,
           "elapsed_sec": time.time() - t0}
    with open("step3_r39_extended.json", "w") as f:
        json.dump(out, f, indent=2)
    print(f">> Saved. Elapsed: {time.time()-t0:.1f}s", flush=True)

if __name__ == "__main__":
    main()
