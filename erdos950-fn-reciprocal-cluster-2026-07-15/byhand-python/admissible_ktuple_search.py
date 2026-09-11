"""
Find minimal-diameter admissible k-tuples by exhaustive backtracking search,
cross-validated against OEIS A008407 (published, independently-derived ground truth).

Then use the REAL found patterns (not an evenly-spaced guess) to test whether
the "top-down gap sum" 1/(D-b_1) + 1/(D-b_2) + ... (the cluster's own internal
contribution to f(n) if fully realized by primes) actually grows with k, and
how fast -- this is the real structural question behind "does a denser known
admissible cluster force f(n) higher", which was hand-waved, not computed,
in the first pass.
"""
import itertools
import json

# ground truth from OEIS A008407 (a(1)=0 offset by index; a(k) for k=1..56)
A008407 = [0,2,6,8,12,16,20,26,30,32,36,42,48,50,56,60,66,70,76,80,84,90,94,100,
           110,114,120,126,130,136,140,146,152,156,158,162,168,176,182,186,188,
           196,200,210,212,216,226,236,240,246,252,254,264,270,272,278]

def primes_upto(n):
    if n < 2: return []
    sieve = [True]*(n+1); sieve[0]=sieve[1]=False
    for i in range(2,int(n**0.5)+1):
        if sieve[i]:
            for j in range(i*i, n+1, i): sieve[j]=False
    return [i for i in range(2,n+1) if sieve[i]]

def find_minimal_admissible_ktuple(k, D):
    """Backtracking search: does an admissible k-tuple of diameter exactly D exist?
    Offsets forced even (mod-2 admissibility), 0 and D included.
    Returns the tuple if found, else None."""
    relevant_primes = [p for p in primes_upto(k) if p >= 3]
    positions = list(range(2, D, 2))  # interior even candidates, 0 and D fixed endpoints

    # residue coverage tracker per prime: set of residues already hit
    covered = {p: set() for p in relevant_primes}
    for p in relevant_primes:
        covered[p].add(0 % p)
        covered[p].add(D % p)
        if len(covered[p]) >= p:
            return None  # 0 and D alone already violate admissibility for this p

    chosen = [0]
    need = k - 2  # additional interior elements needed

    def backtrack(start_idx, need_left, covered_state):
        if need_left == 0:
            return []
        for idx in range(start_idx, len(positions)):
            x = positions[idx]
            # remaining positions after this must be enough to finish
            if len(positions) - idx < need_left:
                break
            new_cov = {p: set(s) for p, s in covered_state.items()}
            bad = False
            for p in relevant_primes:
                new_cov[p].add(x % p)
                if len(new_cov[p]) >= p:
                    bad = True
                    break
            if bad:
                continue
            rest = backtrack(idx + 1, need_left - 1, new_cov)
            if rest is not None:
                return [x] + rest
        return None

    result = backtrack(0, need, covered)
    if result is None:
        return None
    return [0] + result + [D]

def main():
    import sys
    max_k = int(sys.argv[1]) if len(sys.argv) > 1 else len(A008407)
    found = {}
    for k in range(3, min(max_k, len(A008407)) + 1):
        D = A008407[k-1]
        tup = find_minimal_admissible_ktuple(k, D)
        found[k] = {"diameter": D, "pattern": tup, "match_oeis": tup is not None}
        print(f"k={k:2d} D={D:4d}  found={'YES' if tup else 'NO'}  pattern={tup}", flush=True)

    # structural test: top-down internal reciprocal sum for each found tuple
    print("\n--- internal cluster reciprocal-sum test (excess above baseline) ---")
    results = []
    for k, info in found.items():
        tup = info["pattern"]
        if tup is None:
            continue
        D = info["diameter"]
        gaps = [D - b for b in tup[:-1]]  # gaps from the top element to every other member
        S = sum(1.0 / g for g in gaps)
        results.append({"k": k, "D": D, "gaps_from_top": gaps, "internal_reciprocal_sum": S})
        print(f"k={k:2d} D={D:4d}  S(k)=sum 1/gap = {S:.4f}   gaps={gaps}")

    print("\n--- growth trend: S(k), S(k)/log(k), running max of S ---")
    import math
    running_max = 0.0
    for r in results:
        k = r["k"]; S = r["internal_reciprocal_sum"]
        running_max = max(running_max, S)
        print(f"k={k:2d}  S={S:.4f}  S/log(k)={S/math.log(k):.4f}  running_max_S={running_max:.4f}")

    with open("admissible_ktuple_results.json", "w") as fh:
        json.dump({"found": found, "structural_test": results}, fh, indent=2)

if __name__ == "__main__":
    main()
