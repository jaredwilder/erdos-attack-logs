# RESULTS — Erdős #950 constructive all-k growth-rate lower bound attempt, 2026-07-17

**Mode:** Pure science, $0 lean line (no LLM steps). Every number below comes from a real deterministic
tool run — pure-Python sieve (no solver needed for the new construction) plus re-derivation from the
existing Z3-certified evidence file. No network, no LLM, no cost.
**Continues:** `dossiers/RESULTS-erdos950-fn-reciprocal-cluster-2026-07-15.md`, which left the portfolio's
"Constructive all-k growth-rate lower bound" brick explicitly **Not attempted**.
**Verdict:** the specific, natural construction tested is **REFUTED** as a growth mechanism (bounded, not
divergent); the broader open brick (does ANY constructive family give unbounded growth, or is the true
extremal `S(k)` itself bounded?) remains **OPEN / inconclusive**. This attempt is the first constructive
(non-search) admissible-tuple family built and tested in this attack lane.

---

## Step 0 — re-verify the existing evidence before building on it (not trusted blindly)

`byhand-python/verify_nested_pattern.py` independently re-derives `S(k)` from the raw `best_pattern`
arrays in `evidence/z3_dense_sweep_results.json` (not copied from the 07-15 dossier's prose) and confirms
exact agreement (`<1e-9`) with the recorded `best_S` values for all 8 tested k (`6..20`). This also
surfaced a real structural fact the 07-15 dossier did not report: the "gap-from-top" multiset `G(k)` of
each independently-Z3-optimized tuple is a strict superset of `G(k-2)` at every one of the 7 consecutive
pairs tested (`G(6)⊂G(8)⊂G(10)⊂...⊂G(20)`, always adding exactly 2 new, strictly larger elements). Since
each `(k, W)` instance is solved by a fresh `z3.Optimize()` call with no shared state between different
`k`, this nesting is an emergent property of the extremal tuples themselves, not a search-order artifact.
Recorded here as a genuine, verified, but unexplained observation — not used as a proof technique below
(the actual construction takes a different, unconditional route; see Step 1).

## Step 1 — the construction (`byhand-python/constructive_rough_family.py`)

For target `k`, let `P(k)` = the odd primes `≤ k`. Define
`C(k) = { x ≥ 0 : x even, and (x+1) is not divisible by any prime in P(k) }`
(the classical "k-rough number" sieve, restricted to even numbers and shifted by one — the same mechanism
behind Jacobsthal's function / maximal prime-gap constructions). Take `tup(k)` = the `k` smallest elements
of `C(k)` (always includes `0`, since `0+1=1` has no prime factors), `W = max(tup(k))`,
`S(k) = Σ 1/(W − x)` over the other `k−1` elements — **the exact objective the Z3 optimizer maximized**,
here computed for one explicit, closed-form-derivable family instead of searched for.

**Admissibility is proven by construction, not by search or empirical check**: every element is even
(admissible for `p=2`), and every element satisfies `x ≢ −1 (mod p)` for every odd prime `p≤k` by
definition of the sieve — i.e. residue `p−1` is *never* occupied, for every `k`, unconditionally. This is
strictly stronger than the Z3 scripts' own admissibility requirement (which only forces the two forced
endpoints off the avoided residue; here no element at all sits on it).

**Independent cross-check** (`brute_force_admissible_check`, a completely separate code path — direct
residue-coverage counting, the same check the Z3 scripts encode): confirmed `True` for every `k` tested
up to `k=300` (`evidence/constructive_rough_family_results.json`).

**Sanity check against ground truth**: at `k=6` the construction reproduces the Z3-certified optimum
exactly (`S=0.9306`, ratio `1.0000`). At `k=8..20` it captures `55%–92%` of the true Z3-optimal `S(k)`
(`evidence/constructive_rough_family_results.json`, `"vs_z3_optimum"`), confirming it is a real, valid,
non-trivial (not a token) lower-bound family — not merely "technically admissible but numerically inert."

## Step 2 — pushing the construction far beyond k=20 (cheap: pure sieve, no solver)

Because the construction needs no search once the prime list is fixed, it is far cheaper than Z3 dense
sweeps and was run to `k=7000` (`evidence/constructive_rough_family_robustness_results.json`), with a
second, independent residue choice (avoid residue `1 mod p` instead of `p−1 mod p`, equally valid and
provably admissible for the identical reason) to check the result isn't an artifact of one arbitrary
choice:

| variant | k range tested | S(k) min | S(k) max | S(k) mean | linear fit slope (S vs ln k) | R² |
|---|---|---|---|---|---|---|
| avoid residue `p−1` | 20..7000 | 0.689 | 1.104 | 0.940 | +0.00106 | 0.0003 |
| avoid residue `1` | 20..7000 | 0.579 | 1.354 | 0.960 | +0.04030 | 0.0754 |

Both variants: `S(k)` **oscillates in a bounded band** (roughly `[0.58, 1.36]`) all the way to `k=7000`,
with an essentially flat regression against `ln(k)` (near-zero slope, near-zero `R²` — i.e. the finite
data show no meaningful linear trend at all, let alone a strong one). Neither variant shows anything
resembling the `S(k)` climb seen in the true Z3-optimal search (`0.93→1.263` over `k=6..20`, i.e. that
climb is coming from the solver actively hunting denser structure across the *whole* admissible search
space — not from this fixed-recipe sieve).

## Honest verdict

**Refuted**: the natural, well-motivated conjecture that a simple fixed-residue-avoidance ("k-rough
number") constructive family would itself exhibit unbounded (or even clearly positive-trending) growth in
`S(k)` is refuted by direct computation — robust across two independent residue choices and out to
`k=7000` (350× further than any previously-computed data point in this attack lane). A short heuristic
argument via Mertens' theorem is *consistent with* this outcome (density of admissible small gaps below
the sieve shrinks like `~1/ln(k)` while the required window grows like `~k·ln(k)`, so a naive product
estimate for the reciprocal-sum contribution stays roughly constant rather than diverging) — this is
offered as directional intuition only, **not** a proof; no rigorous asymptotic theorem is claimed.

**Not refuted, still open**: whether the TRUE extremal `S(k)` (the Z3-certified maximum over ALL admissible
k-tuples, not this one fixed recipe) is bounded or unbounded as `k→∞`. This construction only shows that
*this specific, cheap, non-adaptive family* fails to capture growth — it says nothing about whether a
smarter, adaptively-optimized construction could. The load-bearing open brick — "derive a formula/
construction from admissible tuples" that provably grows without bound — remains **not achieved**.

**What is new and real, independent of the refutation**: this is the first non-search-based, unconditionally-
provable-admissible construction built for this attack lane (previously 100% Z3-search, finite-k only).
It gives an honest, closed-form-derivable (not brute-forced) constructive lower bound on `S(k)` for every
`k` — just not a growing one. That is itself a reusable technique (any future candidate construction can
be screened this cheaply, at k in the thousands, before spending Z3 solver time on it) and a real negative
result that narrows the search space for the next attempt (fixed-residue sieve constructions are now a
closed, unproductive branch — the next attempt should look at *adaptive* residue choice, not another
fixed recipe).

## What would need to change for this to become a real brick (updated)

An adaptive construction — one where the avoided residue per prime is chosen as a function of `k` (rather
than fixed once and for all) to actively concentrate small gaps near the top, mirroring what the Z3
optimizer does implicitly — is the natural next attempt. A cheap first probe: does a *greedy* (polynomial-
time, not full SAT/OMT search) residue-selection heuristic recover the Z3-observed nested `G(k)⊂G(k+2)`
structure from Step 0? That is untested and unattempted as of this writing.

## Files

- `byhand-python/verify_nested_pattern.py` — independent re-derivation + nesting check (no new solver calls).
- `byhand-python/constructive_rough_family.py` — the construction, `k=6..20` detail + `k` up to 3000.
- `byhand-python/constructive_rough_family_robustness.py` — 2nd residue variant, `k` up to 7000, linear fit.
- `evidence/constructive_rough_family_results.json`, `evidence/constructive_rough_family_robustness_results.json`.
