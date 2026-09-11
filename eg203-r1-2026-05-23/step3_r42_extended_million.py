"""
EG203 R42 — extend density theorem to M ≤ 1,000,000 and characterize exception structure.

The exception M are M with S(M) > 1 - 2/M. From R39 (M ≤ 100K) we saw 43 such.
What about up to 1M? Do exceptions form a recognizable pattern (HCN multiples)?
Are they all multiples of 5040? Of other smooth values?
"""

import sys, time, json
from sympy import n_order, primerange
from math import lcm
import numpy as np

sys.stdout.reconfigure(line_buffering=True)

M_MAX = 1_000_000
PMAX = 1_500_000

def main():
    t0 = time.time()
    print(f">> R42: extended density theorem, M in [4, {M_MAX:,}], Pmax={PMAX:,}", flush=True)

    print(">> Building universal prime pool...", flush=True)
    primes_pool = []
    cnt = 0
    for p in primerange(5, PMAX + 1):
        cnt += 1
        if cnt % 50000 == 0:
            print(f"   {cnt} primes processed, pool={len(primes_pool)}  ({time.time()-t0:.1f}s)", flush=True)
        try:
            d2 = n_order(2, p); d3 = n_order(3, p)
        except Exception:
            continue
        if d2 > M_MAX or d3 > M_MAX:
            continue
        primes_pool.append((p, d2, d3, lcm(d2, d3)))
    print(f"   Pool: {len(primes_pool)} primes", flush=True)

    print(">> Computing S(M) for all M in [4, M_MAX]...", flush=True)
    S = np.zeros(M_MAX + 1, dtype=np.float64)
    for i, (p, d2, d3, L) in enumerate(primes_pool):
        if i % 1000 == 0:
            print(f"   {i}/{len(primes_pool)} primes contributed  ({time.time()-t0:.1f}s)", flush=True)
        for M in range(L, M_MAX + 1, L):
            S[M] += 1.0 / L
    print(f"   S array built ({time.time()-t0:.1f}s)", flush=True)

    print(">> Identifying exceptions...", flush=True)
    M_arr = np.arange(M_MAX + 1)
    thresh = 1.0 - 2.0 / np.maximum(M_arr, 1)
    exception_mask = S > thresh
    exception_Ms = [int(M) for M in range(4, M_MAX + 1) if exception_mask[M]]
    n_total = M_MAX - 4 + 1
    n_ex = len(exception_Ms)
    n_proven = n_total - n_ex
    print(f">> Total M: {n_total:,}", flush=True)
    print(f">> Exception M: {n_ex:,}", flush=True)
    print(f">> Rigorous negative: {n_proven:,}  ({100*n_proven/n_total:.4f}%)", flush=True)

    # Pattern analysis: are exceptions multiples of 5040?
    mult_5040 = [M for M in exception_Ms if M % 5040 == 0]
    not_mult_5040 = [M for M in exception_Ms if M % 5040 != 0]
    print(f">> Of {n_ex} exceptions: {len(mult_5040)} are multiples of 5040, "
          f"{len(not_mult_5040)} are NOT", flush=True)

    # Are non-multiples-of-5040 multiples of other HCN bases?
    hcn_bases = [2520, 720, 840, 5040, 7560, 7920]
    for base in hcn_bases:
        mults = [M for M in exception_Ms if M % base == 0]
        print(f">> Multiples of {base}: {len(mults)}", flush=True)

    # Show first 20 and last 20 exceptions
    print(">> First 20 exceptions:", exception_Ms[:20], flush=True)
    print(">> Last 20 exceptions:", exception_Ms[-20:], flush=True)

    # Some non-multiples-of-5040 examples
    if not_mult_5040:
        print(">> First 10 non-5040-multiple exceptions:", not_mult_5040[:10], flush=True)
        # Show their S values and divisor structure
        for M in not_mult_5040[:5]:
            n_divs = sum(1 for d in range(1, int(M**0.5)+1) if M % d == 0)
            n_divs = n_divs * 2 - (1 if int(M**0.5)**2 == M else 0)
            print(f"   M={M}: S={S[M]:.4f}, divisors={n_divs}", flush=True)

    # Density of exceptions: how often per 100K M?
    print(">> Exception density per 100K interval:", flush=True)
    for lo in range(0, M_MAX, 100000):
        hi = lo + 100000
        cnt = sum(1 for M in exception_Ms if lo <= M < hi)
        print(f"   [{lo:7,}, {hi:7,}): {cnt:3d} exceptions", flush=True)

    print(flush=True)
    print(f"================ R42 RESULT ================", flush=True)
    print(f"M_max = {M_MAX:,}", flush=True)
    print(f"Rigorous negative: {n_proven:,} of {n_total:,}  ({100*n_proven/n_total:.5f}%)", flush=True)
    print(f"Exceptions: {n_ex:,}  ({100*n_ex/n_total:.5f}%)", flush=True)
    print(f"All exceptions are multiples of 5040: {len(not_mult_5040) == 0}", flush=True)
    print(f"Elapsed: {time.time()-t0:.1f}s", flush=True)

    out = {"M_max": M_MAX, "Pmax": PMAX,
           "n_total": n_total, "n_proven_negative": n_proven, "n_exceptions": n_ex,
           "fraction_proven": n_proven / n_total,
           "all_multiples_of_5040": len(not_mult_5040) == 0,
           "exception_list_first50": exception_Ms[:50],
           "exception_list_last50": exception_Ms[-50:],
           "non_5040_multiples": not_mult_5040[:30] if not_mult_5040 else [],
           "elapsed_sec": time.time() - t0}
    with open("step3_r42_extended_million.json", "w") as f:
        json.dump(out, f, indent=2)

if __name__ == "__main__":
    main()
