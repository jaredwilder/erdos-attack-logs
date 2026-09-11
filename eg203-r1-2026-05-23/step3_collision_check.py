"""
EG203 R1 — Step 3 measurement.

Binary: do greedy base-2 and base-3 covers' shared-prime m-residue demands
        collide, or CRT-merge?

Method:
  1. Enumerate primes p (p notin {2,3}) with ord_p(2) | L2=25200.
     (p=2 separately allowed; for base-3 we use p=2 only for the trivial k=0 slice.)
  2. Enumerate primes p (p notin {2,3}) with ord_p(3) | L3=144.
  3. Greedy-construct (P2,A2) covering Z/L2.
  4. Greedy-construct (P3,A3) covering Z/L3.
  5. Identify shared primes.
  6. For each shared prime p, compute m-residue mod p demanded by each cover.
  7. Report collisions.

No sampling, no Monte Carlo. Exact integer arithmetic.
"""

from sympy import isprime, n_order, mod_inverse
from math import gcd
from functools import reduce
import json
import sys

L2 = 25200
L3 = 144

def multiplicative_order(b, p):
    """ord_p(b) = smallest d>=1 with b^d ≡ 1 mod p. Returns None if gcd(b,p)>1."""
    if gcd(b, p) != 1:
        return None
    return n_order(b, p)

def divisors(n):
    """All positive divisors of n, sorted ascending."""
    ds = []
    i = 1
    while i * i <= n:
        if n % i == 0:
            ds.append(i)
            if i != n // i:
                ds.append(n // i)
        i += 1
    return sorted(ds)

def enumerate_base_primes(b, L, p_bound=20000):
    """All primes p with p!=b, p prime, ord_p(b) | L. Return list of (p, ord_p(b))."""
    out = []
    for p in range(2, p_bound + 1):
        if not isprime(p):
            continue
        if p == b:
            continue
        if gcd(b, p) != 1:
            continue
        d = multiplicative_order(b, p)
        if L % d == 0:
            out.append((p, d))
    return out

def greedy_cover(L, candidates):
    """
    Greedy: at each step pick (p, d, offset a in [0,d)) that covers the most
    uncovered residues in Z/L. Stop when fully covered.
    Returns: list of (p, d, a, residues_covered) and the full covered set.
    """
    covered = [False] * L
    cover_list = []
    used_primes = set()

    while not all(covered):
        best = None
        best_new = 0
        for p, d in candidates:
            if p in used_primes:
                continue
            for a in range(d):
                # residues r ∈ Z/L with r ≡ a mod d
                # number of newly-covered residues
                new = 0
                r = a
                while r < L:
                    if not covered[r]:
                        new += 1
                    r += d
                if new > best_new:
                    best_new = new
                    best = (p, d, a)
        if best is None or best_new == 0:
            return cover_list, covered, "NOT_COVERED"
        p, d, a = best
        used_primes.add(p)
        r = a
        residues = []
        while r < L:
            if not covered[r]:
                residues.append(r)
            covered[r] = True
            r += d
        cover_list.append({"p": p, "ord": d, "offset_a": a, "new_residues": len(residues)})
    return cover_list, covered, "COVERED"

def m_residue_for_base(b, p, a):
    """The base-b cover with chosen offset a demands m ≡ -b^{-a} mod p."""
    binv = mod_inverse(b, p)
    val = (-pow(binv, a, p)) % p
    return val

def main():
    print(">> Enumerating base-2 candidate primes (ord_p(2) | L2=25200)...")
    cand2 = enumerate_base_primes(2, L2, p_bound=200000)
    print(f"   Found {len(cand2)} primes (showing first 30):")
    for p, d in cand2[:30]:
        print(f"     p={p:7d}  ord_p(2)={d}")
    if len(cand2) > 30:
        print(f"     ... and {len(cand2)-30} more")

    print(">> Enumerating base-3 candidate primes (ord_p(3) | L3=144)...")
    cand3 = enumerate_base_primes(3, L3, p_bound=200000)
    print(f"   Found {len(cand3)} primes:")
    for p, d in cand3:
        print(f"     p={p:7d}  ord_p(3)={d}")

    print(">> Greedy base-2 cover construction on Z/L2 (L2=25200)...")
    cov2, _, status2 = greedy_cover(L2, cand2)
    print(f"   Status: {status2}, used {len(cov2)} primes.")
    for entry in cov2:
        print(f"     p={entry['p']:7d}  ord={entry['ord']:3d}  a={entry['offset_a']:3d}  new={entry['new_residues']}")

    print(">> Greedy base-3 cover construction on Z/L3 (L3=144)...")
    cov3, _, status3 = greedy_cover(L3, cand3)
    print(f"   Status: {status3}, used {len(cov3)} primes.")
    for entry in cov3:
        print(f"     p={entry['p']:7d}  ord={entry['ord']:3d}  a={entry['offset_a']:3d}  new={entry['new_residues']}")

    if status2 != "COVERED" or status3 != "COVERED":
        print(">> ABORT: at least one cover did not fully cover its modulus.")
        return

    P2 = {e["p"]: e for e in cov2}
    P3 = {e["p"]: e for e in cov3}
    shared = sorted(set(P2.keys()) & set(P3.keys()))

    print(f">> Shared primes between (P2, P3): {shared}")
    print(">> Per-shared-prime m-residue demands:")
    collisions = []
    matches = []
    for p in shared:
        e2 = P2[p]; e3 = P3[p]
        m2 = m_residue_for_base(2, p, e2["offset_a"])
        m3 = m_residue_for_base(3, p, e3["offset_a"])
        match = (m2 == m3)
        print(f"     p={p:5d}: base-2 demands m ≡ {m2:5d} mod {p:5d} (ord {e2['ord']} a {e2['offset_a']})"
              f" || base-3 demands m ≡ {m3:5d} mod {p:5d} (ord {e3['ord']} a {e3['offset_a']})"
              f" -> {'MATCH' if match else 'CONFLICT'}")
        if match:
            matches.append(p)
        else:
            collisions.append(p)

    print()
    print("================ RESULT ================")
    print(f"Shared primes: {len(shared)}")
    print(f"Matches:       {len(matches)} -> {matches}")
    print(f"Conflicts:     {len(collisions)} -> {collisions}")
    if collisions:
        print("VERDICT: COLLISION DETECTED on at least one shared prime.")
        print("        These specific greedy covers CANNOT CRT-merge into a single m.")
    else:
        print("VERDICT: ALL SHARED PRIMES AGREE.")
        print("        These specific greedy covers CAN CRT-merge.")
    print("========================================")

    out = {
        "L2": L2, "L3": L3,
        "cand2_count": len(cand2), "cand3_count": len(cand3),
        "cov2": cov2, "cov3": cov3,
        "shared_primes": shared,
        "matches": matches,
        "collisions": collisions,
        "verdict": "COLLISION" if collisions else "ALL_MATCH",
    }
    with open("step3_result.json", "w") as f:
        json.dump(out, f, indent=2)
    print(">> Saved step3_result.json")

if __name__ == "__main__":
    main()
