"""
Erdos Problem #950 numerical exploration.
f(n) = sum_{p<n, p prime} 1/(n-p)

Real deterministic computation. No LLM-asserted numbers.
Sieve -> exact primes. FFT convolution -> fast f(n) for all n<=N.
Cross-checked against brute-force direct summation on a smaller range
before trusting the FFT result (float round-off risk with 1/d terms).
"""
import numpy as np
from scipy.signal import fftconvolve
import math
import json

def sieve(n):
    is_p = np.ones(n + 1, dtype=bool)
    is_p[0:2] = False
    for i in range(2, int(n**0.5) + 1):
        if is_p[i]:
            is_p[i*i::i] = False
    return is_p

def f_direct(n, primes_list):
    # exact, O(pi(n)) per call -- used only for cross-check on small range
    total = 0.0
    for p in primes_list:
        if p >= n:
            break
        total += 1.0 / (n - p)
    return total

def main():
    N = 2_000_000
    print(f"sieving up to N={N} ...")
    is_p = sieve(N)
    primes_list = np.nonzero(is_p)[0].tolist()
    print(f"pi(N) = {len(primes_list)}")

    # P[k] = 1 if k is prime else 0, for k=0..N
    P = is_p.astype(np.float64)
    # H[d] = 1/d for d=1..N (H[0] unused / set 0, since n-p>=1 always as p<n integers... actually p<n means gap>=1)
    H = np.zeros(N + 1, dtype=np.float64)
    H[1:] = 1.0 / np.arange(1, N + 1)

    print("convolving (FFT) ...")
    conv = fftconvolve(P, H)
    # conv[k] = sum_{d} P[d] * H[k-d] = sum_{p} [p prime] * 1/(k-p) for k-p in [1,N]
    # f(n) = conv[n], valid for n up to N (index n in conv array, since conv has len 2N+1)
    f_vals = conv[:N + 1]

    # --- cross-check against exact brute force on a modest range ---
    check_range = range(10, 5000)
    max_abs_err = 0.0
    max_rel_err = 0.0
    for n in check_range:
        exact = f_direct(n, primes_list)
        got = f_vals[n]
        err = abs(exact - got)
        max_abs_err = max(max_abs_err, err)
        if exact > 1e-9:
            max_rel_err = max(max_rel_err, err / exact)
    print(f"cross-check n in [10,5000): max_abs_err={max_abs_err:.3e} max_rel_err={max_rel_err:.3e}")

    # --- analysis window: avoid tiny n where log log n undefined/negative ---
    lo = 100
    hi = N
    ns = np.arange(lo, hi + 1)
    fs = f_vals[lo:hi + 1]
    loglogn = np.log(np.log(ns.astype(np.float64)))

    argmin_idx = int(np.argmin(fs))
    argmax_idx = int(np.argmax(fs))
    n_min, f_min = int(ns[argmin_idx]), float(fs[argmin_idx])
    n_max, f_max = int(ns[argmax_idx]), float(fs[argmax_idx])

    ratio = fs / loglogn
    argmax_ratio_idx = int(np.argmax(ratio))
    n_maxratio = int(ns[argmax_ratio_idx])
    maxratio = float(ratio[argmax_ratio_idx])

    # trailing-window minima (does the running min drift toward 1 as n grows?)
    windows = [(100, 10_000), (10_000, 100_000), (100_000, 500_000), (500_000, 1_000_000), (1_000_000, 2_000_000)]
    window_stats = []
    for a, b in windows:
        seg = f_vals[a:b]
        segn = np.arange(a, b)
        segloglog = np.log(np.log(segn.astype(np.float64)))
        window_stats.append({
            "range": [a, b],
            "min_f": float(seg.min()),
            "argmin_n": int(segn[int(np.argmin(seg))]),
            "max_f": float(seg.max()),
            "argmax_n": int(segn[int(np.argmax(seg))]),
            "max_f_over_loglogn": float((seg / segloglog).max()),
        })

    result = {
        "N": N,
        "cross_check_max_abs_err": max_abs_err,
        "cross_check_max_rel_err": max_rel_err,
        "global_min": {"n": n_min, "f": f_min},
        "global_max": {"n": n_max, "f": f_max},
        "global_max_f_over_loglogn": {"n": n_maxratio, "ratio": maxratio},
        "window_stats": window_stats,
    }
    print(json.dumps(result, indent=2))

    out_path = "erdos950_fn_explore_results.json"
    with open(out_path, "w") as fh:
        json.dump(result, fh, indent=2)
    print(f"wrote {out_path}")

if __name__ == "__main__":
    main()
