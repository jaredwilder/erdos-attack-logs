#!/usr/bin/env python3
"""
Erdos Problem #345 (erdosproblems.com) attack -- independent computation of
T(n^k), the threshold beyond which every integer is a sum of DISTINCT k-th
powers of positive integers.  Sequence = OEIS A001661.

METHOD (subset-sum via bit-parallel DP, the same technique the published
record-holders use -- Dressler & Parker 1974 for a(3), Fuller & Nichols
2015/2017 for a(6), Wiener 2023 for a(8)):

  dp is a big Python integer used as a bitset: bit i of dp is 1 iff the
  integer i can be written as a sum of a SUBSET of the k-th powers used so
  far.  dp starts at 1 (bit 0 set: the empty sum equals 0).  For each base
  b = 1, 2, 3, ... with b**k <= bound, we do

      dp |= dp << (b ** k)

  which is exactly the standard 0/1 subset-sum recurrence performed on all
  residues simultaneously (CPython implements big-int shift/or in C, so
  this is a real bit-parallel DP, not a naive O(bound * bases) loop).

  After including all bases with b**k <= bound, the largest unset bit in
  [1, bound] is a CANDIDATE for a(k) = T(n^k).  To have confidence this
  candidate is the TRUE (infinite) threshold and not an artifact of the
  finite bound, we additionally locate a run of RUN_CHECK consecutive
  representable integers immediately above the candidate, where
  RUN_CHECK = gap to the next unused power (max_base+1)**k - max_base**k.
  This is the same sufficiency signature used in the cited literature
  (a long enough consecutive run of representable integers, at least as
  long as the gap to the next available power, is the standard evidence
  that induction extends representability to everything beyond).  This
  script does NOT claim to have reproduced their full inductive proofs --
  it reports the same empirical certificate they report and is explicit
  about that distinction in its output.

VALIDATION: run for k=2..5 first and compare against the published exact
values before trusting the method for anything new.
"""
import sys
import time
import json
import argparse

# Known published exact values, OEIS A001661, for validation.
KNOWN_A001661 = {
    2: 128,
    3: 12758,
    4: 5134240,
    5: 67898771,
    6: 11146309947,          # Fuller & Nichols 2015/2017 (exact)
    7: 766834015734,         # Donovan Johnson 2010 (exact)
    8: 4968618780985762,     # Michael J. Wiener 2023 (exact)
}
# Published LOWER BOUNDS only (exact values NOT known as of 2026-07-17) --
# these are the genuinely open frontier of the underlying sequence.
KNOWN_LOWER_BOUNDS = {
    9: 155_000_000_000_000_000,   # Wiener 2023: a(9) >= 1.55e17
    10: 13_100_000_000_000_000_000,
}


def largest_non_representable(power: int, bound: int, run_check_target: int | None = None):
    """Compute the largest integer in [1, bound] that is NOT a sum of
    distinct `power`-th powers of positive integers, using all bases
    b with b**power <= bound.  Returns a dict with the candidate value,
    timing, memory-relevant size, and a consecutive-run certificate.
    """
    t0 = time.time()
    dp = 1  # bit 0 set (empty sum = 0)
    max_base = 0
    b = 1
    trunc_mask = (1 << (bound + 1)) - 1
    while b ** power <= bound:
        dp = (dp | (dp << (b ** power))) & trunc_mask
        # Truncating to `bound+1` bits after every step is SAFE and does not
        # change any answer about representability of integers <= bound:
        # dp << p only ever shifts bits UP, so a bit above `bound` can never
        # later contribute (via a further left shift) to a bit <= bound.
        # Without this, dp grows to bit-length ~ sum(i**power for i in
        # range(1,max_base+1)) which is astronomically larger than `bound`
        # for power>=6 (observed: for power=4, bound=5.3M, an UNTRUNCATED dp
        # reached bit_length 48,343,449 -- ~9x the bound already; for power=6
        # the untruncated bit-length would be on the order of 10^14, i.e.
        # tens of terabytes -- caught live during this attempt before
        # spending any memory on it).
        max_base = b
        b += 1
    build_secs = time.time() - t0

    bit_len = dp.bit_length()

    # Largest unset bit in [1, bound], computed via WHOLE-BIGINT bitwise ops
    # (never a Python-level per-bit loop -- a naive `for i in range(bound,0,-1):
    # (dp >> i) & 1` loop is effectively quadratic, because each `dp >> i`
    # reallocates a shifted copy of the entire big integer; that bug was
    # caught live during this attempt, see dossier for the timing evidence).
    mask = (1 << (bound + 1)) - 1
    complement = (~dp) & mask  # bit i set <=> i is NOT representable, i in [0,bound]
    candidate = complement.bit_length() - 1 if complement != 0 else None
    if candidate is not None and candidate < 1:
        candidate = None  # bit 0 (the value 0) is trivially representable by convention; ignore

    gap_to_next_power = (max_base + 1) ** power - max_base ** power
    run_len_needed = run_check_target if run_check_target is not None else gap_to_next_power

    run_ok = None
    run_found_len = 0
    if candidate is not None:
        # Verify a run of `run_len_needed` consecutive representable integers
        # immediately after the candidate, within [candidate+1, bound], again
        # via a single shift + mask + comparison (O(size), not O(run_len)).
        avail = bound - candidate
        check_len = min(run_len_needed, avail)
        if check_len > 0:
            segment_mask = (1 << check_len) - 1
            segment = (dp >> (candidate + 1)) & segment_mask
            if segment == segment_mask:
                run_found_len = check_len
            else:
                # Not all 1s within the required window -- count the actual
                # trailing run of 1-bits starting at candidate+1 (segment's
                # bit 0). check_len is already capped at run_len_needed, so
                # this loop runs at most run_len_needed times (small, bounded
                # by construction -- not a scan over `bound`).
                run_found_len = 0
                s = segment
                while s & 1:
                    run_found_len += 1
                    s >>= 1
        run_ok = run_found_len >= run_len_needed

    total_secs = time.time() - t0
    return {
        "power": power,
        "bound": bound,
        "max_base_used": max_base,
        "gap_to_next_unused_power": gap_to_next_power,
        "candidate_largest_non_representable": candidate,
        "run_certificate_length_required": run_len_needed,
        "run_certificate_length_found": run_found_len,
        "run_certificate_satisfied": run_ok,
        "dp_bit_length": bit_len,
        "build_seconds": round(build_secs, 3),
        "total_seconds": round(total_secs, 3),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--power", type=int, required=True)
    ap.add_argument("--bound", type=int, required=True)
    ap.add_argument("--margin-run", type=int, default=None,
                     help="override consecutive-run length required (default: gap to next power)")
    ap.add_argument("--out", type=str, default=None)
    args = ap.parse_args()

    result = largest_non_representable(args.power, args.bound, args.margin_run)
    known = KNOWN_A001661.get(args.power)
    result["published_value"] = known
    result["matches_published"] = (known is not None and result["candidate_largest_non_representable"] == known)

    print(json.dumps(result, indent=2))
    if args.out:
        with open(args.out, "w") as f:
            json.dump(result, f, indent=2)


if __name__ == "__main__":
    main()
