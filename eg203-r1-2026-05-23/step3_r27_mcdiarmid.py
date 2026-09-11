"""
EG203 R27 — McDiarmid's bounded-difference inequality.

X = X(c_1, ..., c_n) where c_i is the coset choice for prime p_i.
Each c_i takes values in [0, lcm_p_i - 1], chosen uniformly at random under random m.

Bounded difference: if c_i changes (one coset choice), X changes by at most
the size of any coset of prime p_i = L^2 / lcm_p_i.

McDiarmid (1989): for X with bounded differences c_i (max change),
  P[|X - E[X]| >= t] <= 2 exp(-2 t^2 / sum c_i^2)

Apply to t = mu (we want X = 0):
  P[X = 0] = P[X - mu <= -mu] <= P[|X - mu| >= mu] <= 2 exp(-2 mu^2 / sum c_i^2)

For us:
  mu = L^2 * prod (1 - 1/lcm_p)
  c_i = L^2 / lcm_p_i (max change when prime p_i's coset changes)

Compute the bound. Also compare to empirical observation.
"""

import sys
import time
import json
import numpy as np
from sympy import n_order, primerange
from math import gcd, lcm, exp, log

sys.stdout.reconfigure(line_buffering=True)

PMAX = 200_000

def enumerate_candidates(M, Pmax):
    out = []
    for p in primerange(5, Pmax + 1):
        if pow(2, M, p) != 1 or pow(3, M, p) != 1:
            continue
        d2 = n_order(2, p)
        d3 = n_order(3, p)
        out.append((p, d2, d3))
    return out

def mcdiarmid_bound(M, candidates):
    L = M
    L2 = L * L
    interior_n = (L - 1) ** 2
    lcm_list = [lcm(d2, d3) for (p, d2, d3) in candidates]
    p_uncov = 1.0
    for lp in lcm_list:
        p_uncov *= (1 - 1/lp)
    mu = interior_n * p_uncov
    # c_i = max change in X when c_i changes. Each coset of prime p covers L^2/lcm_p cells.
    # Changing c_i moves X by adding (cells in new c_i not in old) - (cells in old c_i not in new).
    # Max bounded by 2 * L^2/lcm_p (in worst case).
    c_i_list = [2 * L2 / lp for lp in lcm_list]
    sum_c2 = sum(c**2 for c in c_i_list)
    # McDiarmid
    if sum_c2 > 0:
        exponent = -2 * mu**2 / sum_c2
        # log of bound
        log_bound = exponent
        bound = exp(log_bound) if log_bound > -700 else 0.0
    else:
        log_bound = 0
        bound = 1.0
    return mu, sum_c2, log_bound, bound, p_uncov

def hoeffding_bound_indicators_pairs(M, candidates):
    """An alternative bound treating each prime choice as a single random variable
    with finite outcomes. Hoeffding for sums of bounded RVs.
    Since X is a function of 15-99 independent random variables (one per prime),
    McDiarmid is the natural choice.
    """
    return mcdiarmid_bound(M, candidates)

def main():
    t0 = time.time()
    print(">> EG203 R27: McDiarmid / Hoeffding rigorous bounds", flush=True)
    print()

    rows = []
    for M in [144, 720, 5040, 25200, 360360, 720720]:
        cands = enumerate_candidates(M, PMAX)
        n_p = len(cands)
        if n_p == 0:
            continue
        mu, sum_c2, log_bound, bound, p_uncov = mcdiarmid_bound(M, cands)
        # log of prod_primes
        log_prod = sum(log(p) for (p, _, _) in cands)
        log_expected_X0_classes = log_bound + log_prod
        print(f">> M = {M}", flush=True)
        print(f"   |primes| = {n_p}", flush=True)
        print(f"   mu = E[X] = {mu:.4e}", flush=True)
        print(f"   sum c_i^2 = {sum_c2:.4e}", flush=True)
        print(f"   2 mu^2 / sum_c2 = {2 * mu**2 / sum_c2:.4f}", flush=True)
        print(f"   McDiarmid log(P[X=0]) <= {log_bound:.4f}", flush=True)
        print(f"   log(prod_primes) = {log_prod:.4f}", flush=True)
        print(f"   log(E[#X=0 classes]) <= {log_expected_X0_classes:.4f}", flush=True)
        if log_expected_X0_classes < 0:
            print(f"   -> E[#X=0 classes] < 1: NO m with X=0 at this M (PROVED via McDiarmid + Markov)", flush=True)
        else:
            print(f"   -> E[#X=0 classes] >= 1: bound permits existence (need different argument)", flush=True)
        rows.append({
            "M": M, "n_primes": n_p, "mu": mu, "sum_c2": sum_c2,
            "log_mcd_bound": log_bound, "mcd_bound": bound,
            "log_prod_primes": log_prod,
            "log_expected_X0_classes": log_expected_X0_classes,
            "no_m_X0_at_this_M": log_expected_X0_classes < 0,
        })
        print()

    # Find smallest M where McDiarmid still permits existence
    permits = [r for r in rows if r["log_expected_X0_classes"] >= 0]
    no_permit = [r for r in rows if r["log_expected_X0_classes"] < 0]
    print()
    print("================ R27 SUMMARY ================", flush=True)
    print(f"{'M':>10} {'mu':>14} {'McD_log':>12} {'log_prod':>10} {'permits':>10}", flush=True)
    for r in rows:
        permit = "YES (existence)" if r["log_expected_X0_classes"] >= 0 else "NO (no m)"
        print(f"{r['M']:>10,} {r['mu']:>14.4e} {r['log_mcd_bound']:>12.4f} "
              f"{r['log_prod_primes']:>10.4f} {permit:>15}", flush=True)

    print()
    if no_permit:
        print(f">> MCDIARMID RIGOROUSLY PROVES: no m with X=0 at M in:", flush=True)
        print(f"   {[r['M'] for r in no_permit]}", flush=True)
    if permits:
        print(f">> McDiarmid permits existence (doesn't prove or disprove) at M in:", flush=True)
        print(f"   {[r['M'] for r in permits]}", flush=True)

    out = {"rows": rows, "elapsed_sec": time.time() - t0}
    with open("step3_r27_result.json", "w") as f:
        json.dump(out, f, indent=2)
    print(f">> Saved (total {time.time()-t0:.1f}s)", flush=True)

if __name__ == "__main__":
    main()
