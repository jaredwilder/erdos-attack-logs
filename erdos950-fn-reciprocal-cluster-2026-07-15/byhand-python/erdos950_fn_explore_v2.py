"""
Erdos Problem #950, pass 2. Larger N + structural diagnostics on the extremal points.
f(n) = sum_{p<n prime} 1/(n-p)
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

def nearby_gaps(n, primes_arr, k=8):
    # smallest k gaps (n-p) for primes p<n, i.e. the k primes closest to n from below
    idx = np.searchsorted(primes_arr, n)  # primes_arr[idx-1] is largest prime < n (if n not counted)
    lo = max(0, idx - k)
    window = primes_arr[lo:idx]
    gaps = (n - window).tolist()
    return list(zip(window.tolist(), gaps))[::-1]  # closest first

def main():
    N = 20_000_000
    print(f"sieving up to N={N} ...")
    is_p = sieve(N)
    primes_arr = np.nonzero(is_p)[0]
    print(f"pi(N) = {len(primes_arr)}")

    P = is_p.astype(np.float64)
    H = np.zeros(N + 1, dtype=np.float64)
    H[1:] = 1.0 / np.arange(1, N + 1)

    print("convolving (FFT) ...")
    conv = fftconvolve(P, H)
    f_vals = conv[:N + 1]

    lo = 100
    ns = np.arange(lo, N + 1)
    fs = f_vals[lo:]
    loglogn = np.log(np.log(ns.astype(np.float64)))

    n_min = int(ns[int(np.argmin(fs))]); f_min = float(fs.min())
    n_max = int(ns[int(np.argmax(fs))]); f_max = float(fs.max())

    windows = [(100, 10_000), (10_000, 100_000), (100_000, 1_000_000),
               (1_000_000, 5_000_000), (5_000_000, 10_000_000), (10_000_000, 20_000_000)]
    window_stats = []
    for a, b in windows:
        seg = f_vals[a:b]
        segn = np.arange(a, b)
        segloglog = np.log(np.log(segn.astype(np.float64)))
        window_stats.append({
            "range": [a, b],
            "min_f": float(seg.min()), "argmin_n": int(segn[int(np.argmin(seg))]),
            "max_f": float(seg.max()), "argmax_n": int(segn[int(np.argmax(seg))]),
            "max_f_over_loglogn": float((seg / segloglog).max()),
            "loglog_at_b": float(math.log(math.log(b))),
        })

    diag = {
        "global_min": {"n": n_min, "f": f_min, "nearest_prime_gaps": nearby_gaps(n_min, primes_arr)},
        "global_max": {"n": n_max, "f": f_max, "nearest_prime_gaps": nearby_gaps(n_max, primes_arr)},
    }

    result = {"N": N, "global_min": {"n": n_min, "f": f_min},
              "global_max": {"n": n_max, "f": f_max},
              "window_stats": window_stats, "diagnostics": diag}
    print(json.dumps(result, indent=2))
    with open("erdos950_fn_explore_v2_results.json", "w") as fh:
        json.dump(result, fh, indent=2)

if __name__ == "__main__":
    main()
