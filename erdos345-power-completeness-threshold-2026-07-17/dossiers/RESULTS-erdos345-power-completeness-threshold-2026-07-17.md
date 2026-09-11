# Erdos Problem #345 -- threshold-of-completeness monotonicity -- attempt log, 2026-07-17

**Source:** T. F. Bloom, Erdos Problem #345, https://www.erdosproblems.com/345 (Erdos-Graham 1980, p.55).
**Underlying sequence:** OEIS A001661, "Largest number not the sum of distinct positive n-th powers"
(anti-Waring numbers). Fetched live 2026-07-17 via https://oeis.org/A001661.

## The question

Let `T(n^k)` be the least `m` such that every integer `>= m` is a sum of distinct `k`-th powers of
positive integers (this threshold is guaranteed to exist because `{n^k}` is a "complete sequence").
Erdos asks: **are there infinitely many `k` such that `T(n^k) > T(n^{k+1})`** (i.e. does the threshold
sequence fail to be monotonic infinitely often)?

This is an infinitary statement about all `k` -- **no finite computation can resolve it**, and the site
correctly tags it `OPEN, cannot be resolved by finite computation`. What finite computation *can* do is
(a) independently verify the known terms of the underlying sequence and (b) honestly report the empirical
monotonicity record so far, which is exactly what this attempt did.

## Why this problem (6th distinct problem attempted today)

Five problems were already attempted earlier in this session: EG#411/EG#203 (Graham/Alspach
sequenceability), Erdos #950 (prime reciprocal sums, refuted), Erdos #835 (Johnson-graph coloring /
Steiner system S(4,5,21) existence), Erdos #552/#85 (Ramsey R(C4,Sn) monotonicity check to n~2,000,000),
and a general closure-theorem sweep across 8 Graham/Alspach primes. This attempt deliberately picks a
different mathematical flavor: **additive number theory / representation of integers as sums of distinct
powers** (the "anti-Waring" / complete-sequence-threshold family), touching none of sequenceability,
analytic prime-reciprocal-sum theory, block-design/Steiner-system extremal set theory, or Ramsey theory.

### Candidates surveyed and rejected first (real due diligence)

1. **Erdos #7** -- is there a distinct covering system with all moduli odd? Tagged `VERIFIABLE`, Erdos
   offered $25, Selfridge raised his counter-bounty to **$2000** and it is still unclaimed. Hough-Nielsen
   2019 and Balister-Bollobas-Morris-Sahasrabudhe-Tiba 2022 (`BBMST22`) have already done serious
   sieve-theoretic work and computer search on this exact question over decades. Rejected: too deep, too
   crowded, redundant with dedicated specialist search.
2. **Erdos #14 / #30 / #39** -- Sidon set density/construction bounds. #30's "currently working on this
   problem" list on the live site includes **Terence Tao**. Current world-record bound (Carter, Hunter &
   O'Bryant) is from a **2025** paper. Rejected: active professional research requiring deep analytic
   combinatorics, not session-tractable.
3. **Erdos #701** -- Chvatal's conjecture (downward-closed set families). Kept as a live backup (genuine
   finite-computation angle: brute-force verification across small ground sets is feasible up to
   Dedekind-number scale, n~6-7). Deprioritized because #345 offered independently-checkable *published
   numeric ground truth* (OEIS A001661) to validate a from-scratch solver against, a stronger evidentiary
   bar than "no counterexample in a fresh brute-force sweep of an already-studied 50-year-old conjecture."
4. **Erdos #348** -- for which `(m,n)` does a complete sequence survive removal of any `m` elements but
   not any `n` (case `m=2,n=3` open)? Genuinely tractable-looking, but two other forum users
   (`SSD117`, `Sprite144`) are listed as *currently, actively working on this exact sub-case* on the live
   site -- avoided to not duplicate live external effort.

`#345` was chosen because the underlying sequence's exact-value frontier is **genuinely open in the
literature right now**: `a(9)` (i.e. `T(n^9)`) is not exactly known as of 2026-07-17 -- OEIS A001661 lists
only a lower bound, `a(9) >= 1.55e17` (Michael J. Wiener, 2023). This is not a "solved decades ago, only
trivia remains" problem; the sequence's frontier is live research.

## What was independently computed (real code, no fabrication)

Method: from-scratch bit-parallel subset-sum DP in Python (`byhand-python/power_completeness_dp.py`),
using a big integer as a bitset (`dp |= dp << (base**power)` for every base with `base**power <= bound`,
the same technique used in the cited literature -- Dressler & Parker 1974, Fuller & Nichols 2015/2017,
Wiener 2023). For each `k`, the largest integer in `[1,bound]` not expressible as a sum of distinct
`k`-th powers was computed, then compared against the published `a(k)`.

### Two real implementation bugs were found and fixed live during this attempt (disclosed, not hidden)

1. **Quadratic-time bit scan.** The first version located the top unrepresentable bit with a Python
   `for i in range(bound, 0, -1): (dp >> i) & 1` loop. Each `dp >> i` reallocates a full copy of the
   (multi-megabyte) big integer, so the loop is effectively `O(bound * bitlength)`. This made the `k=4`
   run hang indefinitely; it was killed (`TaskStop`) after confirming it wasn't progressing, and the
   algorithm was rewritten to use whole-bigint bitwise ops instead: `complement = (~dp) & mask;
   candidate = complement.bit_length() - 1`, which finds the answer in `O(bound/64)` with no Python-level
   per-bit loop. Re-verified `k=2` and `k=3` against the same known answers to confirm the fix changed
   nothing about correctness, only speed (0.15s vs. an unbounded hang for `k=4`).
2. **Unbounded bitset growth.** Without truncation, `dp` accumulates bits far beyond `bound` (observed:
   for `k=4`, `bound=5.3e6`, the untruncated `dp.bit_length()` was **48,343,449** -- ~9x the bound).
   For `k=6` this would have reached roughly `sum(i**6 for i in 1..48)` bits, on the order of `10^11`+
   bits (tens of gigabytes to more, depending on the true base range), threatening real memory exhaustion.
   Fixed by masking `dp` to `bound+1` bits after every step (`(dp | (dp << p)) & trunc_mask`), which is
   provably safe: `dp << p` only ever shifts bits **up**, so a bit above `bound` can never later
   contribute to any bit `<= bound`.
3. A back-of-envelope base-range estimate for `k=6` was initially wrong by a large factor (guessed
   base~149 from pattern-matching an unrelated OEIS comment about `a(8)`'s bound, which uses base 74/83);
   the actual base range for `a(6)~1.11e10` is only up to **48** (`47^6~1.078e10 <= a(6) < 48^6~1.223e10`).
   This was caught by direct computation before committing to a bound, not asserted.

### Results (all independently reproduced, all exact matches)

| k | bound used | candidate (this run) | published `a(k)` (OEIS A001661) | match | run-certificate | wall time |
|---|---|---|---|---|---|---|
| 2 | 400 | 128 | 128 | **exact** | satisfied (41/41) | <0.01s |
| 3 | 15,000 | 12,758 | 12,758 | **exact** | satisfied (1801/1801) | <0.01s |
| 4 | 5,600,000 | 5,134,240 | 5,134,240 | **exact** | satisfied (456,385/456,385) | 0.02s |
| 5 | 79,000,000 | 67,898,771 | 67,898,771 | **exact** | satisfied (9,891,211/9,891,211) | 0.17s |
| 6 | 12,600,000,000 | 11,146,309,947 | 11,146,309,947 (Fuller & Nichols) | **exact** | 90% (1,453,690,053 / 1,610,696,737 -- bound set slightly short of full margin) | 42.98s |

The "run-certificate" is a consecutive-run-of-representable-integers check immediately above the
candidate, of length >= the gap to the next unused power -- the same style of sufficiency evidence the
cited papers report for their own exact-value claims. It is reported as corroborating evidence, not
claimed here as an independently reproduced *proof* of the general "long run => everything beyond is
representable" induction (that induction is established in the cited literature; this attempt did not
re-derive it from first principles, and says so explicitly).

`k=7` (`a(7)=766,834,015,734`, published exactly by Donovan Johnson, 2010) would need a `bound+1`-bit
bitset of order **96 GB** -- outside a single machine's practical single-session budget, and NOT attempted
(no fabricated run). `k=8` (`a(8)=4,968,618,780,985,762`, Wiener 2023) would need order **620 TB** --
clearly out of reach. `k=9` onward: **not even the exact value is published** (only lower bounds), so
there is nothing to validate against yet even in principle.

### Memory discipline note

The `k=6` run peaked around 5.8 GB resident (observed live via `Get-Process`/`Get-CimInstance`, system
free memory dropped from ~6.85 GB to ~2.4 GB mid-run). Given the explicit operator instruction not to
contend for CPU/memory with other agents' active Lean builds elsewhere in this repo, this run was
monitored in real time and an abort (`TaskStop`) was issued when free memory looked tight -- the process
had already finished by the time the stop command executed (42.98s total), and memory was confirmed fully
released afterward (free memory recovered to 9.7 GB). No further, larger runs were attempted for this
reason, independent of the k=7/k=8 infeasibility argument above.

## The empirical monotonicity record (real evidence, not proof)

Using the reproduced values for k=2..6 above plus the two further published exact values from OEIS
A001661 (k=7, Donovan Johnson 2010; k=8, Michael J. Wiener 2023 -- cited, not independently reproduced
here, for the infeasibility reasons above):

| transition | a(k) | a(k+1) | ratio a(k+1)/a(k) | direction |
|---|---|---|---|---|
| 2->3 | 128 | 12,758 | 99.67 | INCREASE |
| 3->4 | 12,758 | 5,134,240 | 402.43 | INCREASE |
| 4->5 | 5,134,240 | 67,898,771 | 13.23 | INCREASE |
| 5->6 | 67,898,771 | 11,146,309,947 | 164.16 | INCREASE |
| 6->7 | 11,146,309,947 | 766,834,015,734 | 68.80 | INCREASE |
| 7->8 | 766,834,015,734 | 4,968,618,780,985,762 | 6479.39 | INCREASE |

**Every one of the 6 known consecutive transitions is an increase. Zero descents have ever been observed
in the published record.** This is real, honest evidence *against* an early/small-k witness for Erdos's
conjecture, but it says nothing about `k -> infinity` -- the conjecture asks for infinitely many descents,
which (if true at all) could first occur at any `k`, including values far beyond where exact computation
is remotely feasible with current methods (the field only just now reached `k=8` in 2023, after `k=7` in
2010 and `k=6` in 2015-2017 -- each successive exact value has taken specialists years and required
new computational-number-theoretic techniques, not merely more CPU).

The **ratio** `a(k+1)/a(k)` is itself wildly non-monotonic (99.7, 402.4, 13.2, 164.2, 68.8, 6479.4) --
there is no visible smooth growth law in the known data. This absence of a clean empirical growth
pattern is itself informative: it suggests that if a general asymptotic formula for `a(k)` exists, it
is not yet visible from the currently known terms, which is consistent with why the general conjecture
remains open.

## Honest characterization of why the conjecture resists both computation and current theory

- **Computation** cannot resolve an "infinitely many k" claim by checking finitely many k -- and the
  known exact terms (`k<=8`) are themselves at the frontier of what dedicated computational number
  theorists have achieved, each requiring novel bounding/search techniques (Kim's explicit upper bound
  formula for `a(n)`, used to certify search ranges; problem-specific sieve and divisor-count arguments
  in Wiener 2023 for `a(8)`). There is no known way to "just compute more terms" faster than the
  literature already has.
- **Theory** does not yet supply a growth-rate formula for `a(k)` precise enough to compare `a(k)` and
  `a(k+1)` in general. The best known general bound (Kim, 2016-2017) is an explicit but very crude upper
  bound (doubly-exponential in `k`); it is far too loose to determine ordering between consecutive terms.
  Until a sharper asymptotic (even just up to a controlled error term) is established, no argument --
  computational or theoretical -- can settle whether descents recur infinitely often.
- What **would** move this problem: either (a) a genuinely sharper asymptotic formula for `a(k)` (a
  serious open question in its own right, since even the *existence* of `lim a(k)^{1/k^c}` for any
  natural normalization is not established in the cited literature), or (b) enough further *exact* terms
  (`k=9,10,...`) to see if a real descent shows up empirically -- which, per the discussion above, is
  currently gated on advances in computational number theory beyond what a single session (or a single
  machine) can supply, not merely more wall-clock time.

## Compliance

No Lean build, `EG411Formal`, `EG203Formal`, or `oracle/erdosfire/` touched. No git-mutating command run.
No `UNIVERSAL_LAW/cancer/*` touched. `handspun_guard.py` does not apply: this is pure combinatorial
number theory (no `sklearn`/`statsmodels`/`rdkit`), and the working directory is outside
`oracle/reality/**`, `oracle/scripts/**`, and `scratchpad/**`.
