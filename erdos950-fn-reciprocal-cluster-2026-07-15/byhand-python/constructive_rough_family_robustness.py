"""
Robustness check on constructive_rough_family.py's honest negative result (S(k) appears bounded,
not growing, out to k=3000 for the residue-(p-1) construction). Two questions:

  (1) Is "no growth" specific to the choice of avoided residue (p-1 mod p), or does it hold for a
      different fixed-residue choice too? Test residue = 1 (mod p) as a second, independent,
      equally-valid, provably-admissible construction (x=0 sits at residue 0, never at residue 1,
      so avoiding residue 1 is legal for the same reason avoiding p-1 was).
  (2) Does the bounded behavior persist further out (k up to 8000, still cheap pure-sieve compute)?

Also fits a plain linear regression of S(k) against ln(k) over the measured range (descriptive
only -- NOT a proof of convergence, just quantifies the sign/magnitude of any trend that exists in
the finite data actually computed).
"""
import json
import math

def primes_upto(n):
    if n < 2:
        return []
    sieve = [True] * (n + 1)
    sieve[0] = sieve[1] = False
    for i in range(2, int(n ** 0.5) + 1):
        if sieve[i]:
            for j in range(i * i, n + 1, i):
                sieve[j] = False
    return [i for i in range(2, n + 1) if sieve[i]]

def build_family(k, avoid_offset, max_x_mult=6000):
    """avoid_offset c: for each odd prime p<=k, avoid residue c mod p (c must be != 0 mod p for
    every relevant p, which holds for any FIXED small c not divisible by any prime <=k -- c=1 and
    c=-1(=p-1) both trivially satisfy this since |c|=1)."""
    odd_primes = [p for p in primes_upto(k) if p >= 3]
    tup = []
    x = 0
    cap = k * max_x_mult
    while len(tup) < k:
        if x > cap:
            return None
        ok = True
        for p in odd_primes:
            r = (x - avoid_offset) % p if avoid_offset >= 0 else (x + (-avoid_offset)) % p
            if r == 0:
                ok = False
                break
        if ok:
            tup.append(x)
        x += 2
    W = tup[-1]
    gaps = [W - b for b in tup[:-1]]
    S = sum(1.0 / g for g in gaps)
    return {"k": k, "W": W, "S": S}

def linreg(xs, ys):
    n = len(xs)
    mx = sum(xs) / n
    my = sum(ys) / n
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    sxx = sum((x - mx) ** 2 for x in xs)
    slope = sxy / sxx if sxx else float("nan")
    intercept = my - slope * mx
    # R^2
    yhat = [slope * x + intercept for x in xs]
    ss_res = sum((y - yh) ** 2 for y, yh in zip(ys, yhat))
    ss_tot = sum((y - my) ** 2 for y in ys)
    r2 = 1 - ss_res / ss_tot if ss_tot else float("nan")
    return slope, intercept, r2

def main():
    ks = [20, 40, 80, 150, 250, 400, 600, 900, 1300, 1800, 2500, 3500, 5000, 7000]
    variants = {"avoid_p_minus_1": -1, "avoid_residue_1": 1}
    all_results = {}
    for name, offset in variants.items():
        print(f"\n=== variant: {name} (avoid residue {'p-1' if offset==-1 else offset} mod p) ===")
        rows = []
        for k in ks:
            r = build_family(k, offset)
            if r is None:
                print(f"k={k}: did not converge (cap hit) -- reported honestly")
                continue
            rows.append(r)
            print(f"k={k:5d}  W={r['W']:9d}  S={r['S']:.5f}  S/ln(k)={r['S']/math.log(k):.5f}")
        xs = [math.log(r["k"]) for r in rows]
        ys = [r["S"] for r in rows]
        slope, intercept, r2 = linreg(xs, ys)
        s_vals = [r["S"] for r in rows]
        print(f"  linear fit S ~ a*ln(k)+b over k={ks[0]}..{ks[-1]}: slope={slope:.5f}  intercept={intercept:.4f}  R^2={r2:.4f}")
        print(f"  S(k) range observed: min={min(s_vals):.4f}  max={max(s_vals):.4f}  mean={sum(s_vals)/len(s_vals):.4f}")
        all_results[name] = {
            "rows": rows, "slope_vs_lnk": slope, "intercept": intercept, "r2": r2,
            "S_min": min(s_vals), "S_max": max(s_vals), "S_mean": sum(s_vals) / len(s_vals),
        }

    with open("../evidence/constructive_rough_family_robustness_results.json", "w") as fh:
        json.dump(all_results, fh, indent=2)
    print("\nwrote ../evidence/constructive_rough_family_robustness_results.json")

if __name__ == "__main__":
    main()
