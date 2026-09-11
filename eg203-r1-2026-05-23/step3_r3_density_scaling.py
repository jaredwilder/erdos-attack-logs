"""
EG203 R3 — density-fraction sum behavior as LCM scales.

For symmetric LCM L2=L3=M along an HCN-style sequence, compute
  S(M) = sum over primes p != 2, 3, p <= Pmax, with ord_p(2)|M AND ord_p(3)|M,
         of 1 / lcm(ord_p(2), ord_p(3)).
Track also: |P(M)| (number of candidate primes), largest candidate, log values.

This is the necessary-condition density for 2D-interior coverability of EG203.
"""

from sympy import isprime, n_order, primerange
from math import gcd, lcm, log
import json
import time

# Pmax: hard ceiling on enumerated primes.
PMAX = 200000  # ~17,984 primes up to 200K
M_SEQUENCE = [
    144,        # = 2^4 * 3^2
    720,        # = 2^4 * 3^2 * 5
    5040,       # = 2^4 * 3^2 * 5 * 7
    25200,      # = 2^4 * 3^2 * 5^2 * 7
    27720,      # = 2^3 * 3^2 * 5 * 7 * 11
    360360,     # = 2^3 * 3^2 * 5 * 7 * 11 * 13
    720720,     # = 2^4 * 3^2 * 5 * 7 * 11 * 13
    12252240,   # = 720720 * 17
    232792560,  # = 12252240 * 19 (close to LCM(1..20))
]

def order_or_none(b, p):
    if p == b or gcd(b, p) != 1:
        return None
    return n_order(b, p)

def compute_S(M, primes_list):
    """S(M) over primes_list."""
    S = 0.0
    candidates = []
    for p in primes_list:
        if p == 2 or p == 3:
            continue
        # ord_p(b) | M iff b^M ≡ 1 mod p
        if pow(2, M, p) != 1:
            continue
        if pow(3, M, p) != 1:
            continue
        # both conditions hold
        d2 = n_order(2, p)
        d3 = n_order(3, p)
        lcm23 = lcm(d2, d3)
        S += 1.0 / lcm23
        candidates.append({"p": p, "d2": d2, "d3": d3, "lcm": lcm23, "contrib": 1.0/lcm23})
    return S, candidates

def main():
    t0 = time.time()
    print(f">> Enumerating primes p <= {PMAX:,}")
    primes_list = list(primerange(2, PMAX + 1))
    print(f"   {len(primes_list):,} primes total")
    print()

    results = []
    for M in M_SEQUENCE:
        tS = time.time()
        S, cands = compute_S(M, primes_list)
        npc = len(cands)
        largest = cands[-1]["p"] if cands else 0
        max_contrib = max((c["contrib"] for c in cands), default=0)
        elapsed = time.time() - tS
        print(f"M={M:12,d}  |cand|={npc:5d}  S(M)={S:.6f}  largest_p={largest:7d}"
              f"  max_contrib={max_contrib:.6f}  ({elapsed:.1f}s)")
        results.append({
            "M": M, "n_candidates": npc, "S": S,
            "largest_prime": largest,
            "max_single_contribution": max_contrib,
            "elapsed_sec": elapsed,
            "candidates_top10": sorted(cands, key=lambda c: -c["contrib"])[:10],
        })

    print()
    print("================ SUMMARY ================")
    print(f"{'M':>14} {'logM':>10} {'|cand|':>8} {'S(M)':>10} {'S/loglogM':>12}")
    for r in results:
        M = r["M"]
        llM = log(log(M)) if M > 2 and log(M) > 1 else 0
        s_norm = r["S"] / llM if llM > 0 else 0
        print(f"{M:>14,} {log(M):>10.4f} {r['n_candidates']:>8d} {r['S']:>10.6f} {s_norm:>12.4f}")

    # Diagnostics: trend
    if len(results) >= 2:
        first = results[0]
        last = results[-1]
        if last["S"] > first["S"] * 1.5 and last["S"] >= 1.0:
            verdict = "DIVERGENT_AND_EXCEEDS_1"
        elif last["S"] > first["S"] * 1.5:
            verdict = "GROWING_BUT_BELOW_1"
        elif last["S"] < first["S"] * 1.1:
            verdict = "BOUNDED"
        else:
            verdict = "SLOW_GROWTH"
        print()
        print(f"VERDICT: {verdict}")
        print(f"  S(min M={first['M']}) = {first['S']:.6f}")
        print(f"  S(max M={last['M']}) = {last['S']:.6f}")
        print(f"  Ratio: {last['S']/first['S']:.4f}x")

    out = {
        "Pmax": PMAX,
        "M_sequence": M_SEQUENCE,
        "results": results,
        "verdict": verdict if len(results) >= 2 else "INSUFFICIENT",
        "total_elapsed_sec": time.time() - t0,
    }
    with open("step3_r3_result.json", "w") as f:
        json.dump(out, f, indent=2)
    print(f">> Saved step3_r3_result.json (total elapsed {time.time()-t0:.1f}s)")

if __name__ == "__main__":
    main()
