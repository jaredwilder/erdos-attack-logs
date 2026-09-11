# RESULTS — `erdos950_fn_reciprocal_cluster_20260715`

**Mode:** Pure science, $0 lean line (no LLM steps; every number below comes from a real tool run — Python sieve, Z3 SMT/OMT solver, backtracking search — never from a model asserting it)
**Verdict:** HOLD — evidence gathered on one specific mechanism, problem remains OPEN
**Date:** 2026-07-15
**Replication artifacts:** `byhand-python/*.py` (all five scripts, run as-is reproduce every number in `evidence/*.json`)

---

## What this is, and what it is not

Erdős Problem #950 (`f(n) = sum_{p<n prime} 1/(n-p)`; liminf=1? limsup=infinity? f(n)=o(log log n) for all n?) is explicitly tagged by erdosproblems.com as open and **not resolvable by finite computation**. This attack does not claim otherwise. It tests one named, specific mechanism behind the limsup=infinity sub-question — Terence Tao's own forum comment that dense prime clusters plausibly force f(n) upward under Hardy-Littlewood-strength assumptions — and reports what the actual numbers say about that mechanism, nothing more.

## Step 0 — Ground truth (verified against primary sources, not recalled)

- Site classification confirmed via live page read: "This is open, and cannot be resolved with a finite computation."
- The one *settled* background claim (`(1/x)∑ f(n)^2 → 1`) is proven unconditionally — elementary sieve + PNT, no RH/density hypothesis needed — via Ofir Gorodetsky, MathOverflow 508491, Feb 2026. This resolves a doubt Tao stated on the problem's own forum thread. Not our discovery; verified, not invented.
- A formal Lean statement of all three sub-claims already exists, `sorry`-stubbed, in `google-deepmind/formal-conjectures` — no proof attempted there either.

## Step 1 — Real numerics on f(n) itself (sieve + FFT convolution)

`byhand-python/erdos950_fn_explore.py` / `_v2.py`: sieve to N=2×10⁷, f(n) computed for every n via FFT convolution against the 1/d kernel, cross-checked against exact brute-force summation on n∈[10,5000) — max error 1.8×10⁻¹⁵ (float-precision floor). Global min 0.602 at n=223 (unbeaten through 2×10⁷ candidates); global max 2.632 at n=8,573,450, structurally traced to a genuine dense prime cluster (gaps 1,3,7,9,13,19,21,31 to nearest primes below). Consistent with both conjectures; proves neither. `evidence/erdos950_fn_explore_v2_results.json`.

## Step 2 — Backtracking search for minimal admissible k-tuples, cross-validated

`byhand-python/admissible_ktuple_search.py`: independent backtracking search for minimal-diameter admissible k-tuples, **validated against OEIS A008407 as ground truth — 28/28 exact diameter matches, k=3 through k=30**. This confirmed a real methodological trap: minimal-*diameter* patterns are NOT the same optimization target as maximal-*reciprocal-sum* patterns. The naturally-occurring cluster found in Step 1 (S≈1.80 at k=8) beats the diameter-optimal k=8 pattern (S≈0.55) on the metric that actually matters for f(n). `evidence/admissible_ktuple_results.json`.

## Step 3 — Z3 (SMT/OMT) exact optimization of the correct target

`byhand-python/z3_max_reciprocal_admissible.py`, `z3_dense_sweep.py`: for fixed window W and tuple size k, find the *provably maximal* admissible k-subset's `sum 1/(W - b_i)` — a linear pseudo-boolean optimization (objective coefficients are fixed rationals once W is fixed; admissibility encoded as one-residue-avoided-per-prime constraints). Cross-check: Z3's true optimum at each OEIS-minimal diameter exceeded the backtracking search's incidental value every time (e.g. k=8: Z3 finds 1.019 vs backtracking's 0.549 at the same W=26) — confirms Step 2's finding, this time by exact solver rather than by comparison to one lucky natural example.

Dense per-k window sweep (`evidence/z3_dense_sweep_results.json`), 384 solver calls total:

| k | best-known S(k) | S(k)/log(k) |
|---|---|---|
| 6 | 0.9306 | 0.5194 |
| 8 | 1.0190 | 0.4900 |
| 10 | 1.0836 | 0.4706 |
| 12 | 1.1352 | 0.4568 |
| 14 | 1.1760 | 0.4456 |
| 16 | 1.2100 | 0.4364 |
| 18 | 1.2386 | 0.4285 |
| 20 | 1.2631 | 0.4216 |

## Honest verdict

S(k) climbs monotonically across every k tested (6→20), but the **increments shrink steadily** (0.088, 0.065, 0.052, 0.041, 0.034, 0.029, 0.025) and `S(k)/log(k)` **declines** monotonically. This shape is more consistent with convergence to some ceiling than with unbounded growth. It does not refute Tao's "seems likely" intuition (k=20 is nowhere near asymptotic territory, and this sweep only searches within a bounded window per k, not the true global optimum over all windows), but it does not support it either. **HOLD.** No claim of progress toward resolving Erdős #950 is made. The genuine open question this surfaces — is there a *constructive* (not search-based) family of admissible patterns with a provable, unbounded reciprocal-sum growth rate as k→∞ — was identified but not attempted here.

## What would need to change for this to become a real brick

Per the doctrine established on EG#411/EG#203: search results at finite k are a lookup table, not a theorem, no matter how far k is pushed. The load-bearing move would be a *constructive* proof — an explicit, parametrized (in k) admissible-pattern family with a proven closed-form lower bound on its reciprocal-sum, analogous to the ω-ladder's unconditional bound on EG#411. That was scoped, not built, in this pass.
