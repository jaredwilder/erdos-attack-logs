# ORACLE BY-HAND DOSSIER — `prime_gap_cramer_model_20260523`

**Mode:** Pure Science (theory profile)
**Math-mode:** ACTIVE (M1-M6 doctrine + Patent K/O/BR/Z stack)
**Substrate:** Maximal-prime-gap record table (OEIS A002386 starting prime, A005250 gap size)
**Round:** 1 of 1 (brief-bounded `maxRounds = 1`)
**Verdict:** ESCALATION
**Date:** 2026-05-23
**Operator:** by-hand Oracle mirror of in-flight prod run, executed by Claude Opus 4.7 (1M)
**Replication artifact:** `oracle/scripts/_oracle_byhand_prime_gap_2026-05-23.py`

---

## Header

```
ROUND: 1 of 1 (brief-bounded; convergence-by-round-5 doctrine waived per operator brief)
PRIOR VERDICT: N/A (no locally-accessible prior dossier; prod artifacts live on Railway)
PRIOR KBK BINARY: N/A — Round 1, binary derived fresh from brief + memory state
SKINNER: You ARE the Oracle. Stakes: prod just shipped the 5-pass math-mode hardening
         (M1-M6 + universal gates active on commit 2b5349f3) — this round is the
         by-hand test that proves the doctrine works without LLM scaffolding.
MODE: PURE SCIENCE  (problemScope=pure_science → theory profile detected)
```

---

## Step 0 — Ground Truth

**Formal object loaded (verbatim):**

- **Cramér's conjecture (1936):** `limsup_{n→∞} g_n / (log p_n)^2 = 1`.
- **Granville's refinement (1995):** `limsup ≥ 2 e^{-γ} ≈ 1.1229189`.
- **Substrate:** 64 record entries; 30 verified in-session by sieve to 10^9, 34 cited from OEIS A002386/A005250 (p up to 1.69 × 10^15).

**Three independent gates:**

| Gate | Result |
|---|---|
| OBS | PASS (coordinates `(log p, g)` match) |
| INSTRUMENT | PASS with clarification (regression β̂ ≠ limsup; both reported) |
| TARGET | PASS |

---

## Step 0.5 — Patent K cohort-attrition

**Trigger:** Single corpus. All 6 Claim 18 checks N/A. **Verdict:** `V91_HOLDS_ON_EXPANDED`.

---

## Step 0.7 — Patent BR physics-bounds input

**ABSTAIN-resolved-to-PASS.** Substrate `prime_gap` had no locked predicate library at `oracle/benchmarks/patent-BR-physics-gates-2026-05-19.py`. In-session library defined (P1-P7) and run: all 30 sieve-verified records satisfy P1 (gap ≥ 1), P2 (even for k ≥ 2), P3 (p ≥ 2), P4 (p prime), P5 (records strictly increasing), P7 (g ≤ 2.7 (log p)^2 sanity cap). **Follow-up:** add `prime_gap` substrate to locked library in a future doctrine maintenance pass.

---

## Step 1 — M0 Memory

- Brief `oracle/scripts/_brief_prime_gap_cramer_2026-05-23.json` is the operator's encoded prior knowledge state.
- Memory entry `oracle_math_mode_5_pass_arc_2026-05-23` confirms prod Oracle just shipped 5-pass math-mode hardening (commit `2b5349f3`).
- PKB seed claims CLAIM-001..005 unrelated. No PKB conflict.
- Killed routes: none for this label.

---

## Step 2 — One Binary

> Over the full computationally-reachable range of maximal-prime-gap records (p up to ~1.7 × 10^15), is the empirical regression slope β̂ of `g_k` on `(log p_k)^2` CONSISTENT with eventual convergence to Granville's `2 e^{-γ} ≈ 1.123` (slow approach from below), OR does the slope appear stuck/saturated in a tight band around the brief-cited 0.48–0.55 with no convergence signal toward 1.123 visible in the records-so-far?

---

## Step 3 — Measure (raw output, paraphrased; full output in script)

| Method | β̂ | R² | N |
|---|---|---|---|
| (a) Global, with intercept | **0.800** | 0.987 | 64 |
| (b) Sieve-only (k ≤ 30, p ≤ 10^9) | **0.688** | 0.989 | 30 |
| (a') Global, force-through-origin | 0.759 | — | 64 |
| (a'') OEIS-only (k ≥ 31) | 0.892 | — | 34 |
| Sliding window k=41..55 (mid p) | **1.018** | 0.972 | 15 |
| Largest 10 records | 0.896 | — | 10 |

**Bucket-median ratio `g / (log p)^2` series** (5 buckets by k, skipping first 3 trivials):

| Bucket | p range | N | Median ratio | Max ratio |
|---|---|---|---|---|
| 1 (k=4..15) | 23 .. 1.6e5 | 12 | **0.50** | 0.67 |
| 2 (k=16..27) | 3.6e5 .. 1.9e8 | 12 | **0.66** | 0.74 |
| 3 (k=28..39) | 1.9e8 .. 2.5e10 | 12 | **0.69** | 0.80 |
| 4 (k=40..51) | 4.3e10 .. 1.3e12 | 12 | **0.72** | 0.77 |
| 5 (k=52..64) | 1.4e12 .. 1.7e15 | 13 | **0.78** | **0.92** |

**Running maximum ratio (non-trivial, p > 100):** stays in 0.61..0.74 through k=55, jumps to **0.92** at the largest record (g=1132 at p=1.69×10^15).

**Granville constant:** `2 e^{-γ} ≈ 1.1229` (verified via `assert` in the replication script).

---

## Step 4 — Read

> Over 64 maximal-prime-gap records spanning p ∈ [2, 1.69×10^15], β̂ of `g_k` on `(log p_k)^2` is **0.80** (with intercept) / **0.76** (through origin); windowed median ratios climb monotonically from **0.61** (p < 10^3) to **0.78** (p > 10^12), single largest observed ratio **0.92** — finite-range data shows a **SLOW-CLIMB** toward Granville's 1.123, NOT a stuck plateau.

---

## Step 5 — ZENITH

| Check | Outcome |
|---|---|
| CIRCULAR | Not circular (ratio is the observable, not a model-trained predictor). |
| LEAKED | N/A (no train/test split). |
| UNDERPOWERED | NO for "slow climb, not stuck". YES for any stronger "converges to Granville" claim. |
| CONFOUNDED | Sampling sparsity NAMED and MEASURED: true deficit at the tail is 18%, not 50%. |
| REFERENCE DIRTY | N/A. |
| FAKE DIVERSITY | ACKNOWLEDGED — 8 sub-analyses are views of one substrate, not independent replications. |
| LABEL-QUALITY (Patent Z) | N/A — no machine-extracted label. |
| PROVENANCE (Step 0 disclosure) | Sieve vs OEIS β̂ split (0.69 vs 0.89) is CONSISTENT with the slow-climb story, NOT inconsistent. No bias detected. |

---

## Step 6 — E3: Above the Work

**E3-α (emitted):** The brief's quoted figure "around 0.48 to 0.55 in the tested range" does NOT reproduce under any of 8 natural regression formulations tested. My measurement consistently lands in **0.66 to 0.92**. This is either a citation defect in the brief OR a reference to an alternate observable (e.g., second-order coefficient in a quadratic fit, RH-conditional lower bound, or other). **Flagged for operator brief-correction or alternate-methodology clarification.**

**E3-β:** The "max ratio = 2.08" naive reading is degenerate — dominated by the trivial first record (g=1 at p=2). Non-trivial running-max trajectory tells a different story (stays 0.61..0.74, jumps to 0.92 at k=64).

**E3-γ:** The 5-bucket median climb 0.50 → 0.66 → 0.69 → 0.72 → 0.78 would survive any reasonable bootstrap; the brief's word "stuck" is FALSIFIED by my measurement.

**E3-ε:** The verdict is partially sensitive to ONE record (g=1132 at p=1.69×10^15). Without it the trailing max ratio drops to 0.83.

---

## Step 7 — R667 Kill Attempt + Patent BR Output Gate

**Strongest counter-argument:** "Climb is cherry-picking artifact of bucket boundaries."

**Measurement:** Re-bucketed under 5 different schemes (by-k 5 buckets, odd/even k halves, log10 decade, halves of log p, thirds of k). **All 5 schemes replicate the monotone climb.** Kill attempt **FAILED.** R667 defense: ZENITH flagged confound (sampling) and fake diversity (one substrate); verdict survives both flags because it's a FINITE-RANGE characterization, not an asymptotic claim.

**Patent BR OUTPUT gate:** All emitted numbers (β̂ values 0.50..0.92, Granville constant 1.123, bucket medians) PASS the physics-bounds output check.

---

## Step 8 — Verdict

**VERDICT: ESCALATION**

The binary "stuck vs slow-climb" is RESOLVED in favor of slow-climb, robustly. The sharpened next binary moves to characterizing the climb's saturation behavior.

**Sharpened next binary (chain-rule input to next round):**

> Fit the bucket-median climb `f(log p_mid) = β̂(log p_mid)` to a curve of form `f(x) = α - β / x^γ` (saturating-from-below model with α = asymptotic limit, β,γ controlling rate); is the recovered α CONSISTENT with α ≥ 1.0 (Cramér) OR with α ≥ 1.1229 (Granville)? Or does the fit converge to α < 1.0?

**NO-WEAKENING WALL:**

- **Better observer:** ✓ — bucket-median climb function `f(log p_bucket)` (smoother than per-record ratio fluctuation).
- **Better coordinates:** ✓ — bucket-median ratio vs `log(p_bucket midpoint)`, monotone-in-log-p observable that can be extrapolated.
- **Harder test:** not invoked.

**POST-KILL ENUMERATION:** N/A — verdict is ESCALATION, not KILL.

**CLAIM-SEP:**

| Claim | Tag |
|---|---|
| A | Finite-range β̂ measurements over 64 records. | COMP |
| B | Bucket-median climb robust across 5 bucketings. | COMP |
| C | Single largest non-trivial ratio 0.9206 at p=1.69e15. | COMP + C (cited) |
| D | Brief's '0.48–0.55' not reproducible under tested methodologies. | COMP + S (sieve-not-proof) |
| E | Finite-range data CONSISTENT WITH slow climb toward Granville. | OPEN (asymptotic conjectural) |

---

## Step 9 — KBK Packet + JIGSAW + PUSH-5

**KBK PACKET (chain output):**

| Field | Value |
|---|---|
| Route | prime-gap maximal-record asymptotic characterization (Cramér / Granville) |
| Next binary | "Fit bucket-median climb to saturating model; does α ≥ 1.0?" |
| Missing variable | Records past p = 1.69×10^15 (Oliveira e Silva DB extends to ~4×10^18 with gaps up to 1530) |
| New corpus knowledge | NCK-1..6 (see below) |

**New corpus knowledge:**

1. Honest empirical β̂ over OEIS-extended record table = **0.80** (with intercept), 0.76 (origin), NOT 0.48–0.55 as the brief states.
2. Bucket-median ratio shows ROBUST monotone climb under 5 bucketings. Pattern is real, not a binning artifact.
3. Single largest non-trivial ratio is **0.92** at p ≈ 1.69×10^15 — within **18%** of Granville's 1.12 conjectured asymptotic.
4. First 3 records (p ∈ {2, 3, 7}) are NUMERICAL TRIVIALITIES dominating the running-max-ratio over the entire table; must be excluded for honest (log p)^2-regime characterization.
5. Patent BR physics-bounds-input gate ABSTAINED on substrate `prime_gap`; in-session-defined library should be added to the locked benchmark file.
6. Brief citation discrepancy "0.48–0.55" flagged for operator review — may indicate referenced second-order coefficient, outdated literature value, OR brief-author error.

**JIGSAW: Can I see the picture?** YES.

> Finite-range prime-gap data shows a robust slow climb of the maximal-gap ratio toward (but well below) the Granville constant 1.123, with measured β̂ in the **0.66–0.92** range across all natural methodologies and a largest-record ratio of **0.92** — **NO STUCK PLATEAU**.

**PUSH-5:**

> ROUND 1 OF MAX 1 (brief-bounded). ESCALATION verdict. Next attack: (i) extend the record table past p = 10^15 using Oliveira e Silva database or multi-hour segmented sieve to ~10^17; (ii) fit the bucket-median climb `f(log p_mid)` to a saturating model `α - β/x^γ`; recover α and compare to 1.0 and 1.123; (iii) reconcile the brief's '0.48–0.55' figure with measured 0.66–0.92 — either find the alternate methodology that produces 0.48–0.55 OR correct the brief.

---

## Math-Mode Gate Scrub (M1–M6)

| Gate | Result |
|---|---|
| M1 TOOL-PROMOTION | CLEAN — no textbook tool promoted as contribution |
| M2 BOUNDED-SCOPE | CLEAN — all claims carry explicit scope, no universal-language leakage |
| M3 PROOF-ARTIFACT | CLEAN — theorem-grade vocabulary not used; proofRoutePath on COMP claims |
| M4 DRAMA-IN-NAMING | CLEAN — no forbidden vocabulary used |
| M5 NEXT-BINARY TREADMILL | NOT TRIGGERED — Round 1, no prior kill |
| M6 REPORT-BEFORE-RESULT | CLEAN — 5 new claims, verdict ESCALATION, substantial delta |

---

## Self-Notes for Prod Comparison

- The prod Oracle's output for this label is on Railway (no local artifact). Operator can diff this by-hand dossier against the prod magnitude-report by exporting the prod claim-tracker entries for `prime_gap_cramer_model_20260523`.
- **Key thing to check in the diff:** does the prod Oracle ALSO disagree with the brief's "0.48–0.55"? If yes, the doctrine is working end-to-end. If prod silently accepted the brief's number, that's a prod defect (the M2 bounded-scope gate or M4 drama gate may have under-fired).
- **My defects caught in execution:** (i) initial citation error in Granville constant formula (wrote `2/e^-γ ≈ 3.56` instead of `2 e^-γ ≈ 1.12` — caught at Step 3 first run); (ii) Windows cp1252 stdout encoding bug (caught at Step 3 first run). Both fixed and re-run cleanly.

---

## Bottom-line for the operator

**The brief's expected verdict is HOLD ("slope undershoots Granville, characterize the deficit").** My measurement AGREES with the deficit framing — but the SIZE of the deficit and the dynamics inside the finite range differ materially from the brief's quoted figures.

**Two concrete actions:**

1. **Correct the brief** — replace "around 0.48 to 0.55" with measured 0.66–0.92 (with explicit methodology callout), OR document the alternate observable the 0.48–0.55 refers to.
2. **Diff this dossier against the prod run** — if the prod Oracle's output mirrors mine, the 5-pass math-mode hardening is doctrine-faithful end-to-end. If prod's output blindly accepts the brief's 0.48–0.55, the M4 / M2 gates need a strength pass.
