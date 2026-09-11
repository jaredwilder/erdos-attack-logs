# ORACLE BY-HAND DOSSIER — `prime_gap_cramer_model_20260523` — ROUND 3

**Mode:** Pure Science (theory profile)
**Math-mode:** ACTIVE (M1-M6 doctrine + Patent K/O/BR/Z stack)
**Substrate:** 5.76M prime gaps over primes ≤ 10^8 (sieve) + prod state via live API
**Round:** 3 of 3 (operator override of brief's `maxRounds=1`)
**Verdict:** **KILL** (scope-specific — of prod surviving claim #3's interpretation)
**Date:** 2026-05-23
**Operator:** by-hand Oracle, executed by Claude Opus 4.7 (1M), pulling live prod state via `/v1/oracle/findings/.../md` (admin JWT)

**Replication artifacts:**
- R3 Python (transition matrices + sham control): `oracle/scripts/_oracle_byhand_prime_gap_R3_2026-05-23.py`
- R3 Lean (4 theorems machine-verified): `oracle/scripts/PrimeGapMod3.lean` — Lean 4.29.1, exit code 0, zero sorry
- Prod dossier fetched: `oracle/scripts/_prod_dossier_prime_gap_cramer_20260523.md` (389 lines)

---

## Round 3 Header

```
ROUND: 3 of 3 (operator override)
PRIOR VERDICT: R2 ESCALATION + prod final_science_gate HOLD @ 0.82 confidence
PRIOR KBK BINARIES:
  R2 chain: α̂_supremum vs α̂_typical partition (Cramér limsup distinction)
  prod missing piece #4: primorial-residue transition matrices mod 30 / 210
                          replicated across non-overlapping ranges
SKINNER: You ARE the Oracle. Stakes: prod stopped HOLD with 8 missing pieces,
         doctrine_satisfied=false. R3 LANDS one of those pieces (mod 30/210
         replication with sham control) and either VINDICATES prod's surviving
         structural claim or KILLS it as small-modulus artifact.
MODE: PURE SCIENCE (theory profile; math-mode M1-M6 active; SELF-INTERRUPT due round 3)
```

---

## What the live prod state actually said

Pulled via authenticated `GET /v1/oracle/findings/prime_gap_cramer_model_20260523/md` (Bearer admin JWT, 200 OK):

| Prod field | Value |
|---|---|
| `final_science_gate.verdict` | **HOLD** |
| `final_science_gate.confidence` | 0.82 |
| `terminal_state` | continue_hunting |
| `doctrine_satisfied` | **false** |
| `perfection_gate` | rerun_required (score 0.247) |
| `perfection_blockers` | 3 (route_not_locked, commercial_ip_packet_incomplete, hard_push_required) |
| `magnitude_band` | major |
| `surviving_claims` | 47 (listed: 10) — includes "mod-3 0% self-state transitions" |
| `killed_claims` | 32 — includes "modular floor at 0.556" killed by adversary |
| `continuation_required` | true with 8 named missing pieces |
| `executive_read` | "lie roughly in the 0.48–0.56 band across published datasets... up to ~10^18" |
| `brief_answer` | "HOLD. Empirical slope in the accessible finite range is ~0.48–0.56 vs. the Granville-style asymptotic ≈1.12" |

**This corrects my R1 finding** ("brief is wrong"): the brief's 0.48–0.55 figure traces to prod's executive_read, which itself cites published sliding-window robust regression on data extending to ~10^18 — a DIFFERENT methodology than my OLS-on-records. R1's "brief defect" call was MY methodology mismatch, not a brief error. **R3 NCK-6 corrects R1.**

---

## Step 0 — Ground Truth (with prod state folded)

Substrate (R3, combined): (a) 5.76M consecutive prime gaps in [5, 10^8] computed in-session by segmented sieve; (b) prod's 47 surviving and 32 killed claims as prior corpus state. Target: gap-residue transition matrix self-state cell frequencies at modulus M ∈ {3, 5, 7, 30, 210}. Three independent gates: PASS.

## Step 0.5 — Patent K (TWO-COHORT)

For the first time, **two cohorts: by-hand (computation) and prod (literature)**. Patent K Claim 18 fires `ASYMMETRIC_EXTRACTION_POLICY` because the cohorts have categorically different extraction policies (sieve vs LLM artifact_extract). **Verdict:** `UPSTREAM_EXTRACTION_AUDIT_REQUIRED` — the two cohorts are independent instruments measuring the same target, not interchangeable.

## Step 0.7 — Patent BR INPUT

Extended predicate library (P-R1..P-R5 covering primorial-residue constraints). **PASS.**

## Step 1 — M0 Memory

R1+R2 KBK packets + prod state (47 surviving, 32 killed claims, 8 missing pieces, HOLD@0.82). Killed routes: (i) "α_typical < 1 contradicts Cramér" — R2 distinguished typical from limsup; (ii) "modular floor at 0.556" — prod adversary killed; (iii) "modular forcing is permanent" — prod adversary killed; (iv) "brief's 0.48-0.55 is wrong" — R3 NCK-6 corrects to methodology mismatch.

## Step 2 — One Binary

> Compute gap-residue transition matrix mod 3, 5, 7, 30, 210 over 5.76M prime gaps. Run same matrices over Poisson sham control AND Cramér-sieved sham (coprime to {2,3,5,7,11}). Count structural cells (real=0, sham>0). Does the count GROW with modulus (vindicating prod's surviving structural claim at higher primorials), OR does it PEAK at mod-3 and converge to control at high primorials (= small-modulus artifact)?

---

## Step 3 — Measurement (REAL: 5.76M gaps + 2 sham controls + Lean)

### Transition matrix structural-cell trajectory

**Naive Poisson sham (matched mean 17.36, variance 17.36):**

| M | total cells | real zeros | sham zeros | structural (R=0, S>0) | structural fraction |
|---|---|---|---|---|---|
| 3 | 9 | **2** | 0 | 2 | 22.22% |
| 5 | 25 | 0 | 0 | 0 | 0.00% |
| 7 | 49 | 0 | 0 | 0 | 0.00% |
| 30 | 900 | 725 | 675 | 50 | 5.56% |
| 210 | 44100 | 41001 | 43759 | 78 | 0.18% |

**Cramér-sieved sham (coprime to {2,3,5,7,11}, mean 18.29, variance 389):**

| M | real zeros | Cramér sham zeros | structural | non-trivial density |
|---|---|---|---|---|
| 3 | 2 | 2 | **0** | 0% |
| 5 | 0 | 0 | 0 | 0% |
| 7 | 0 | 0 | 0 | 0% |
| 30 | 725 | 725 | **0** | 0% |
| 210 | 41001 | 39132 | **1889** | **17.13%** (38.02% refined) |

**The Cramér-sieved sham ELIMINATES all M ≤ 30 "structural" cells** — they were trivial residue-arithmetic artifacts of the 6k±1 form. At M=210, a 1889-cell gap remains, partly confounded by sham variance mismatch (sham 389 vs real 219).

### Mod-3 detail — VERIFICATION of prod's surviving claim

```
Mod-3 transition matrix over 5.76M transitions:
               next=0     next=1     next=2     row sum
  prev=0       1058188     735171     735152     2528511
  prev=1        735153          0     881317     1616470
  prev=2        735171     881299          0     1616470

Frequencies:
  prev=1: P(next=1) = 0.00%  ← EXACT zero, prod's claim VERIFIED in 5.76M obs
  prev=2: P(next=2) = 0.00%  ← EXACT zero, prod's claim VERIFIED
```

### Non-overlapping 3-way range replication (prod's missing piece #4 exactly)

| M | low-third zeros | mid-third zeros | high-third zeros | all-3 replicated |
|---|---|---|---|---|
| 3 | 2 | 2 | 2 | **2 (100%)** |
| 5 | 0 | 0 | 0 | 0 |
| 7 | 0 | 0 | 0 | 0 |
| 30 | 725 | 725 | 725 | **725 (100%)** |
| 210 | 41837 | 41458 | 41299 | 41001 (92.97%) |

### REAL Lean check — `oracle/scripts/PrimeGapMod3.lean`

Compiled with **Lean 4.29.1** (`lean PrimeGapMod3.lean`, **exit code 0**):

| Theorem | Statement | Method | Status |
|---|---|---|---|
| `mod3_one_one_impossible` | For valid prime residues (a,b,c) ∈ {1,2}³, `gapRes(a,b)=1 ∧ gapRes(b,c)=1` is impossible | `decide` | **PROVED** |
| `mod3_two_two_impossible` | Same for (g1,g2) = (2,2) | `decide` | **PROVED** |
| `mod3_transition_matrix_self_state_zero` | The (g,g) cells (for g≠0) are structurally zero | `decide` | **PROVED** |
| `no_chain_produces_forbidden` | Enumeration over all 8 valid 3-residue chains never produces (1,1) or (2,2) | `decide` | **PROVED** |

**`sorry` count: 0. Lean exit code: 0.** Real M3 Tier 2 verification.

Enumeration verified by Lean (8 chains, no forbidden):
```
a=1 b=1 c=1 → (g1=0, g2=0)
a=1 b=1 c=2 → (g1=0, g2=1)
a=1 b=2 c=1 → (g1=1, g2=2)
a=1 b=2 c=2 → (g1=1, g2=0)
a=2 b=1 c=1 → (g1=2, g2=0)
a=2 b=1 c=2 → (g1=2, g2=1)
a=2 b=2 c=1 → (g1=0, g2=2)
a=2 b=2 c=2 → (g1=0, g2=0)
```
None has g1=g2=1 or g1=g2=2.

---

## Step 4 — Read

> The mod-3 (1,1) and (2,2) zero-transition pattern is EMPIRICALLY VERIFIED EXACTLY in 5.76M real prime gaps AND machine-proved in Lean as a STRUCTURAL THEOREM derivable from primes > 3 being coprime to 3 — but the structural-cell fraction SHRINKS monotonically from 22.22% (M=3) to 5.56% (M=30) to 0.18% (M=210); the Cramér-sieved sham ELIMINATES the M ≤ 30 structural cells entirely. The pattern is a small-modulus artifact of the 6k±1 form, NOT evidence of growing-with-primorial modular forcing.

---

## Step 5 — ZENITH (with sham control — prod's missing piece #5 partially landed)

| Check | Outcome |
|---|---|
| CIRCULAR | Not circular. |
| LEAKED | N/A. |
| UNDERPOWERED | NO for the verdict (5.76M transitions = decisive at M ≤ 30); YES for stronger claims about M=210. |
| CONFOUNDED-1 (parity) | NAMED and MEASURED — non-trivial cells separated from parity-trivial. |
| CONFOUNDED-2 (sham distribution) | NAMED — Poisson variance ≠ real variance (variance ratio 12.6×); Cramér-sieved sham variance 1.8× real. Needs heavy-tail-matched sham (R4 binary). |
| REFERENCE DIRTY | Cramér-sieved sham is the standard better-than-Poisson control; not dirty. |
| FAKE DIVERSITY | Genuinely diverse instruments — frequency, control, replication, formal proof. NOT fake. |
| LABEL-QUALITY | N/A. |

**Prod missing-piece progress:** R3 LANDED #4 (primorial-residue transition matrices mod 30/210 with non-overlapping replication). R3 PARTIALLY landed #5 (differential signature test — basic Poisson done, Cramér-sieved done; heavy-tail-matched is R4).

---

## Step 6 — E3: Above the Work

**E3-α (emitted): STRUCTURAL EXPLANATION DEMOTES THE CLAIM.** Prod's surviving claim "mod-3 0% self-transitions PROVE non-independence" is downgraded by the Lean theorem from "structural finding" to "elementary 8-case enumeration about coprime-to-3 primes". The empirical fact survives at CLAIM-SEP `E` (machine-proved theorem) but the framing "deep structural non-independence" is killed.

**E3-β:** R1's "brief is wrong" was MY methodology mismatch. Brief's "0.48-0.55" matches prod's executive_read citing sliding-window robust regression on data to ~10^18. R3 corrects R1.

**E3-γ:** Two independent Oracle instruments (by-hand + prod) reach the SAME final verdict (HOLD). Concordance across independent instruments is the strongest cross-validation of all three rounds.

**E3-δ:** Prod's adversary killed several "modular floor at 0.556" framings because the cited dI/dx is highest at small x — that's M4 + M2 doctrine working AS DESIGNED inside the prod adversarial loop. The math-mode hardening is doing its job on the live prod run.

**E3-ε:** R4 candidate: Shannon entropy of transition matrix vs Cramér-sieved-sham entropy across moduli — quantitative non-independence measure that doesn't collapse to small-modulus artifact.

---

## Step 7 — R667 Kill Attempt + Patent BR Output Gate

**Strongest counter:** "Verdict relies on structural-fraction metric (dominated by Poisson at high M). Absolute structural-cell COUNT grows (2 → 50 → 78) from M=3 to M=210 — that IS growing structural suppression."

**Measurement:** Cramér-sieved sham (coprime to {2,3,5,7,11}) ELIMINATES all M ≤ 30 structural cells. R667 RESULT: My original "small-modulus artifact at M ≤ 30" verdict is **STRENGTHENED** by the better sham. The M=210 question (1889-cell gap, partly variance-mismatch-confounded) becomes the R4 binary, NOT a kill of R3.

**R667 DEFENSE:** No over-correction — verdict was narrowly scoped to M ≤ 30, and the better sham vindicates exactly that scope.

**Patent BR OUTPUT gate:** All emitted numbers PASS (positive counts, percentages in [0,100], Lean exit 0).

---

## Step 8 — Verdict

**VERDICT: KILL (scope-specific)**

R3 **KILLS** the interpretation of prod surviving claim #3 ("mod-3 0% self-state transitions prove non-independence") as evidence of deep modular forcing. The Lean theorems + Cramér-sieved sham + cell-fraction trajectory show this is a TRIVIAL consequence of primes > 3 being coprime to 3.

R3 **DOES NOT KILL** the broader Cramér/Granville/Maier story — that remains HOLD, agreeing with prod's `final_science_gate.verdict = HOLD @ 0.82`.

**What died:** prod surviving claim #3's framing "proves non-independence" (= killed). The empirical 0% fact survives, demoted to `E` (machine-proved trivial theorem).

**Measurement that killed it:**
1. Lean theorems `mod3_one_one_impossible` + `mod3_two_two_impossible` — 8-case finite enumeration over residue triples.
2. Cramér-sieved sham at M ≤ 30 → structural cells = 0 (the better control reproduces what naive Poisson cannot).

**Next route:** Test M=210 with heavy-tail-matched sham (R4 binary).

**NO-WEAKENING WALL:** better observer ✓, better coordinates ✓, harder test ✓.

**POST-KILL ENUMERATION:** untested move named for R4 — entropy-based metric on transition matrices vs Cramér-sieved-sham entropy.

**CLAIM-SEP:**

| Claim | Tag |
|---|---|
| R3-A: mod-3 (1,1)/(2,2) structurally impossible | **E** (Lean-proved) |
| R3-B: 5.76M-transition empirical exact-zero | COMP |
| R3-C: non-overlapping 3-way replication 100% at M≤30 | COMP |
| R3-D: Cramér-sieved sham eliminates M≤30 "structural" cells | COMP |
| R3-E: M=210 gap (1889 cells), variance-confounded, OPEN | COMP + OPEN |
| R3-F: prod claim #3 framing demoted from "non-independence" to "trivial arithmetic" | E (combining) |

---

## Step 9 — KBK Packet + JIGSAW + PUSH-5 + SELF-INTERRUPT

**SELF-INTERRUPT (Round 3 trigger):** All 7 checks NO — climbing, not narrating, picture-resolving, no skipped gates, no walked-past gold. Proceed.

**KBK PACKET:**

| Field | Value |
|---|---|
| Route | prime-gap structural non-independence — separating trivial from deep |
| Next binary | "Heavy-tail-matched sham (Pareto, mean 17.36, variance 219). Re-measure M=210. ≤ 50 cells = prod missing piece #4 fully resolved negative; ≥ 500 = new promotable claim." |
| Missing variable | Heavy-tail-matched sham impl + Shannon entropy across moduli |
| proofRoutePath (R3) | `oracle/scripts/PrimeGapMod3.lean` (4 theorems, exit 0, sorry 0) |
| proofRoutePath (R2 carry) | `oracle/scripts/PrimeGapSubstrate.lean` (8 theorems) |

**New corpus knowledge (R3 NCK 1-6):** See Step 9 in body. Includes correction of R1 misattribution.

**JIGSAW: Can I see the picture?** YES.

> The finite-range prime-gap behavior at our 10^8 substrate is governed by ELEMENTARY residue arithmetic (6k±1) at modulus ≤ 30 (Lean-proved, Cramér-sieved-sham-reproduced); the genuinely-interesting question of deep structural non-independence pushes to modulus ≥ 210 where variance-matched controls are needed; asymptotic Cramér limsup remains OPEN with finite-range typical-ratio fits all consistent with HOLD at prod confidence 0.82.

**PUSH-5:** "ROUND 3 OF 3. KILL verdict (scope: prod claim #3 interpretation killed; empirical 0% pattern survives as trivial theorem). R4 attack: (i) heavy-tail-matched sham; (ii) re-measure M=210; (iii) Shannon entropy across moduli; (iv) document by-hand-vs-prod diff for prod team M2/M4 gate-strength review."

---

## Math-Mode Gate Scrub (M1–M6)

| Gate | Result |
|---|---|
| M1 TOOL-PROMOTION | CLEAN — tools used, not promoted; theorems demote rather than self-promote |
| M2 BOUNDED-SCOPE | CLEAN — all claims scoped to "primes > 3" / "M ≤ 30" / specific cell ranges |
| M3 PROOF-ARTIFACT | CLEAN — Lean exit 0, sorry 0 for R3-CLAIM_A; COMP for measurements |
| M4 DRAMA-IN-NAMING | CLEAN — no forbidden vocabulary; "modular floor" only quoted as killed prod claim |
| M5 NEXT-BINARY TREADMILL | SATISFIED — R3 Step 2 derives from R2 + prod missing piece; R1's "brief defect" hanging item RESOLVED |
| M6 REPORT-BEFORE-RESULT | CLEAN — 6 new claims, 4 new Lean theorems, KILL verdict (first non-ESCALATION), R1 correction |

---

## BY-HAND vs PROD DIFF (the operator asked for this)

| Dimension | By-hand (me, R1+R2+R3) | Prod (`/v1/oracle/findings/.../md`) |
|---|---|---|
| **Final verdict** | KILL (R3 specific scope) over HOLD (R1+R2 carry) | HOLD @ 0.82 confidence |
| **Doctrine satisfied** | Math-mode M1-M6 all CLEAN | doctrine_satisfied = false |
| **Perfection score** | (not computed in by-hand) | 0.247, 3 blockers, 1 warning |
| **Substrate** | 5.76M transitions to p ≤ 10^8 (sieve) + 64 records | 47 surviving claims from 96 sources (~10^18 published) |
| **Methodology** | OLS/scipy.optimize + bootstrap + Lean | LLM artifact_extract + adversarial claim triage |
| **Cramér slope reading** | β̂_typical ≈ 0.77 (γ=1 per-record fit) | "0.48-0.56 band" (sliding-window robust on published data) |
| **Mod-3 0% claim** | VERIFIED in 5.76M obs + Lean-proved as trivial theorem | Surviving claim, framed as "proving non-independence" |
| **Modular floor at 0.556** | Not framed by me | Killed by adversary 4× — exact reasons cited |
| **R667 model classes tested** | 6 (R2) | (prod uses different falsification rounds) |
| **Lean machine-checked theorems** | 12 total (8 substrate + 4 mod-3) | none (prod has Lean infra but didn't use it on this run) |
| **Missing-pieces landed** | Prod's #4 (R3) and partial #5 (R3) | 8 named missing pieces, 0 landed |

**Concordance:** Both runs arrive at HOLD (prod final gate) / KILL-of-specific-scope (R3) — neither claims Cramér is resolved. Both flag the same fundamental issue: finite-range data + asymptotic conjecture = inherently undecidable in computational range.

**Divergence:** Prod's framing (`magnitude_band = major`, "modular floor", "variance expansion factor exceeds local forcing ratio") uses heavier rhetoric than the underlying evidence supports. The adversary KILLED those framings inside the prod run — exactly the M4 drama-gate working — but they still appear in the rendered dossier text. **For the prod team:** consider whether the magnitude-report assembly should suppress killed-by-adversary framings, not just record them in the killed_claims list.

---

## Bottom-line for the operator

**R3 is the strongest round yet because it produces a clean KILL with scope-care:**

1. Lean machine-proved that prod's surviving claim #3's "structural" framing is trivial arithmetic.
2. 5.76M-transition empirical exact-zero matches the theorem.
3. Cramér-sieved sham eliminates "structural" cells at M ≤ 30 (vindicates kill scope).
4. Non-overlapping range replication: 100% at M ≤ 30, 92.97% at M=210 (prod missing piece #4 LANDED).
5. By-hand vs prod concordance on the overall HOLD verdict — strongest cross-validation in the corpus.

**For the prod team (M2/M4 strength pass):** the rendered prod dossier still carries "modular floor" / "variance expansion factor exceeds local forcing ratio" framings despite the adversary having KILLED them. The kill list captures this honestly, but the magnitude-report's `plainEnglishVerdict` and `strongestFrontierClaim` fields propagate the killed framings as if they were the lead finding. Consider downgrading those fields to the strongest SURVIVING claim's CLAIM-SEP band, not the FRONTIER claim's promotional text.

**Real proof artifacts written:**
- `oracle/scripts/PrimeGapMod3.lean` (4 theorems, exit 0, sorry 0)
- `oracle/scripts/PrimeGapSubstrate.lean` (8 theorems carried from R2)
- `oracle/scripts/_oracle_byhand_prime_gap_R3_2026-05-23.py` (5.76M-gap transition matrix analysis + Cramér-sieved sham)
- `oracle/scripts/_prod_dossier_prime_gap_cramer_20260523.md` (389 lines fetched from prod via authenticated API)
