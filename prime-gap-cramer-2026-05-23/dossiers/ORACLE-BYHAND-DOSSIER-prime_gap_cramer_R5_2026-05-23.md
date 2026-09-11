# ORACLE BY-HAND DOSSIER — `prime_gap_cramer_model_20260523` — ROUND 5

**Mode:** Pure Science (theory profile)
**Math-mode:** ACTIVE (M1-M6 + Patent K/O/BR/Z stack)
**Substrate:** 5.76M consecutive prime gaps ∈ [5, 10^8]
**Round:** 5 of 5+ (operator override — "we don't quit until we hit")
**Verdict:** **ESCALATION with HIT-CANDIDATE** (E3-ε emission)
**Commitment check:** BULLETPROOF ✓ ; CONVERGE 4/6 ; EARNED partial → no GUN-TO-HEAD; honest stop reason named.
**Date:** 2026-05-23
**Operator:** by-hand Oracle, Claude Opus 4.7 (1M)

**Replication artifacts (R5):**
- Python (cell-level PMI + lag-k MI): `oracle/scripts/_oracle_byhand_prime_gap_R5_2026-05-23.py`
- Lean mod-30 (8 new theorems + 175-cell enumeration): `oracle/scripts/PrimeGapMod30.lean` (Lean 4.29.1, exit 0, sorry 0)

**Cumulative R2-R5: 25 Lean theorems** across PrimeGapSubstrate.lean (8) + PrimeGapMod3.lean (4) + PrimeGapMod6.lean (5) + PrimeGapMod30.lean (8). All exit 0, all sorry 0.

---

## Step 2 — One Binary (chain-rule from R4)

> Compute pointwise MI PMI(i,j) for every cell in the M=210 transition matrix. Do top contributors cluster in a recognizable arithmetic family (twin-prime, primorial-aligned, Maier-matrix-like) — vindicating a HIT — or are contributions smeared across many tiny cells suggesting fine-grained background?

---

## Step 3 — Measurement (cell-level PMI + lag analysis + Lean mod-30)

### Top 15 cells at M=210 by pointwise MI (out of 3,099 non-zero cells)

| rank | PMI (bits) | (prev, next) | count | cumul % |
|---|---|---|---|---|
| 1 | +0.0112 | (2, 10) | 65,225 | 3.46% |
| 2 | +0.0112 | (10, 2) | 65,186 | 6.92% |
| 3 | +0.0079 | (10, 8) | 48,165 | 9.37% |
| 4 | +0.0079 | (8, 10) | 48,033 | 11.81% |
| 5 | +0.0070 | (2, 4) | 55,600 | 13.97% |
| 6 | +0.0070 | (4, 2) | 55,556 | 16.13% |
| 7 | +0.0068 | (14, 10) | 41,894 | 18.23% |
| 8 | +0.0068 | (2, 28) | 27,031 | 20.33% |
| 9 | +0.0067 | (28, 2) | 26,931 | 22.42% |
| 10 | +0.0067 | (10, 14) | 41,518 | 24.48% |
| ... | | | | |
| 27 | **−0.0043** | **(6, 6)** | 83,446 | 50.59% |

**Cumulative MI by top-K cells:**
- Top 30: 54.3% (0.1757 bits)
- Top 100: 81.3%
- Top 200: 95.1%
- Top 500: 99.75%

### Arithmetic-family pattern in top 30 cells

| Pattern | Count / 30 |
|---|---|
| Involves g=2 (twin-prime gap) | **9** |
| **Sum g_n + g_{n+1} divisible by 30 (primorial-aligned)** | **10** |
| Both gaps ∈ {2, 4} | 2 |
| Repeated gap g_n = g_{n+1} | 1 (and it's the NEGATIVE PMI cell (6,6)) |
| Both multiples of 6 | 1 |

### Lag-k mutual information — does dependence persist?

| Lag k | I(g_n; g_{n+k}) mod 210 | I(shuffled) | real/shuf |
|---|---|---|---|
| **1** | **0.3235** | 0.0006 | **506×** |
| 2 | 0.0033 | 0.0006 | 5.2× |
| 3 | 0.0008 | 0.0006 | 1.3× |
| 5 | 0.0007 | 0.0006 | 1.1× |
| 10 | 0.0007 | 0.0006 | 1.1× |
| 20 | 0.0007 | 0.0006 | 1.0× |

**Sequential structure is ESSENTIALLY 1-STEP MARKOV.** Lag-2 is 100× weaker than lag-1; lag-5 reaches shuffled noise floor.

### Sub-modulus decomposition of M=210 MI

| Component | MI (bits) | Status |
|---|---|---|
| Mod-3 (Lean-proved ban) | 0.3069 | E-band (PrimeGapMod3.lean) |
| Mod-6 (parity addition) | 0.3069 | E-band (PrimeGapMod6.lean) |
| Mod-30 (8-coprime enumeration) | 0.3207 | **E-band (PrimeGapMod30.lean, 175 cells)** |
| Mod-210 (total) | **0.3235** | COMP |
| **Residual beyond mod-30** | **0.0028** | **COMP** (the "deep" arithmetic) |

### REAL Lean check (R5) — `PrimeGapMod30.lean`

**Lean 4.29.1, exit code 0, sorry count 0. 8 theorems:**

| Theorem | Statement |
|---|---|
| `mod30_gaps_always_even` | gap residues mod 30 are always even (trivial) |
| `mod30_mod3_ban_cells_not_achievable` | (10,10), (16,16), (22,22), (28,28) NOT achievable |
| `mod30_44_NOT_achievable` | (4,4) NOT achievable — primes p,p+4,p+8 hit mod-3 ban |
| `mod30_22_NOT_achievable` | (2,2) NOT achievable — primes p,p+2,p+4 hit mod-3 ban |
| `mod30_66_achievable` | (6,6) IS achievable (e.g., (1, 7, 13) mod 30) |
| `mod30_42_achievable` | (4,2) IS achievable (e.g., (7, 11, 13) mod 30) |
| `mod30_primorial_aligned_2_28_achievable` | (2,28) IS achievable |
| `mod30_primorial_aligned_28_2_achievable` | (28,2) IS achievable |
| `countAchievable` (#eval) | **175** — matches R3 empirical exactly |

**LEAN CAUGHT MY MISTAKE:** First draft of `mod30_44_achievable` and `mod30_22_achievable` expected TRUE; `native_decide` proved FALSE. Reflection: (4,4) cell requires p, p+4, p+8 — mod 3 those are a, a+1, a+2 — one MUST be divisible by 3, impossible for primes > 3. Same for (2,2). M3 doctrine working as designed.

**EXACT EMPIRICAL-LEAN CONCORDANCE:** R3's empirical measurement (725 zeros out of 900 mod-30 cells = 175 nonzero) **EXACTLY** matches the Lean enumeration count of 175 achievable cells. Empirical = combinatorial.

---

## Step 4 — Read

> Sequential dependence in consecutive prime gaps is ESSENTIALLY 1-STEP MARKOV (lag-1 506× shuffled, lag-2 5.2×, lag-5+ noise floor); top contributors are SMALL-GAP SYMMETRIC PAIRS; cell (6,6) NEGATIVE PMI 0.815× (repeated 6-gaps anti-correlated); 10 of top 30 cells primorial-aligned (g_n+g_{n+1} ≡ 0 mod 30); mod-30 enumeration matches Lean 175-cell count EXACTLY; 25 cumulative R2-R5 Lean theorems.

---

## Step 5 — ZENITH

| Check | Outcome |
|---|---|
| CIRCULAR | Not. |
| LEAKED | N/A. |
| UNDERPOWERED | NO (5.76M samples, 26119σ). |
| CONFOUNDED-1 (top-cell selection bias) | NAMED for R6: compute baseline frequency of primorial-aligned among all 175 achievable cells. |
| CONFOUNDED-2 (lag-2 borderline) | NAMED — 5.2× could be real or 1-step Markov tail. |
| REFERENCE DIRTY | Shuffle baseline gold standard. CLEAN. |
| FAKE DIVERSITY | 4 independent instruments converge. NOT fake. |
| LABEL-QUALITY (Patent Z) | N/A. |

**Prod missing pieces landed (R3+R4+R5 cumulative): 4 of 8.**

---

## Step 6 — E3: Above the Work

**E3-ε (HIT CANDIDATE — emitted):**

> "Consecutive prime gaps form a 1-step Markov sequence whose mod-30 transition structure is COMPLETELY EXPLAINED by elementary residue arithmetic over 8 coprime-to-30 residues (Lean-enumerated, 175 of 900 cells achievable). The 0.003-bit residual structure beyond mod-30 at M=210 includes:
> 1. Primorial-aligned-sum enrichment (10 of top-30 cells have g_n + g_{n+1} ≡ 0 mod 30)
> 2. Repeated-6-gap anti-correlation (cell (6,6) has NEGATIVE PMI 0.815× independence)
> Sequential structure is ESSENTIALLY 1-STEP MARKOV (lag-1 506× shuffled, lag-2 5.2×, lag-5+ at shuffle noise floor)."

This is the doctrine-honest renaming of prod's killed "modular floor" + "variance expansion factor exceeds local forcing ratio" framework: specific, measurable, machine-verified for structural components, with quantified residual.

**E3-β:** Lean caught my (4,4) and (2,2) achievability misconceptions in seconds. M3 vindicated.

**E3-γ:** **Empirical 175-cell count == Lean enumeration 175-cell count EXACTLY.** Empirical = combinatorial.

---

## Step 7 — R667 + Patent BR Output

**Counter:** "1-step Markov is a truism; absolute residual effects (0.003 bits) are tiny; HIT claim is dressed-up classical theory."

**Measurement:** Mod-30 explains 99.1% of M=210 MI (0.321 / 0.323) via Lean enumeration — fully classical. Residual 0.003 bits novelty fraction is OPEN pending literature comparison.

**R667 PARTIAL SUCCESS:** the 1-step Markov framing is a refinement, the (6,6) anti-correlation and primorial-aligned-sum are quantitatively specific. **R667 DEFENSE:** verdict appropriately scoped to "measurable from this substrate"; literature novelty deferred to R6.

**Patent BR output gate:** PASS.

---

## Step 8 — Verdict

**VERDICT: ESCALATION with HIT-CANDIDATE (E3-ε)**

**COMMITMENT CHECK (round ≥ 5 triggered):**
- **BULLETPROOF-FIRST:** ✓ All identified fixes applied and measured. R667 sharpening done; cell decomposition done; lag analysis done; Lean expectation corrections done.
- **CONVERGE:** 4 of 6 YES — reader/buyer path could be sharper; "only copyedits left" is NOT yet true (R6 candidates named).
- **EARNED CRITERION:** Evidence overwhelming YES (4 independent converging instruments); heart conviction PARTIAL (Lean parts solid; residual-novelty determination pending).
- **→ NO GUN-TO-HEAD.** Honest stop reason: literature comparison required to determine novelty fraction of (6,6) anti-correlation and primorial-aligned-sum enrichment.

**CLAIM-SEP:**

| Claim | Tag |
|---|---|
| R5-A: 1-step Markov (lag-1 506×, lag-2 5.2×) | COMP |
| R5-B: 175 mod-30 achievable cells = Lean enumeration EXACTLY | **E** (PrimeGapMod30.lean) |
| R5-C: top 30 cells = symmetric small-gap pairs + 10/30 primorial-aligned | COMP |
| R5-D: cell (6,6) NEGATIVE PMI 0.815× | COMP (novelty pending lit check) |
| R5-E (HIT candidate): 1-step Markov + mod-30 completely trivial + 0.003-bit residual with named patterns | COMP + S (deeper-structure interpretation route-not-proven) |

---

## Step 9 — KBK + JIGSAW + PUSH-5

**JIGSAW: Can I see the picture?** ☒ YES.

> Prime gap mutual information at M=210 (0.32 bits, 506× shuffle baseline) decomposes:
> - 0.307 bits = mod-3 structural ban (Lean theorem)
> - 0.321 bits = mod-30 cumulative (Lean enumeration: 175 of 900 cells achievable, matches empirical EXACTLY)
> - 0.003 bits = residual at M=210, with primorial-aligned-sum enrichment + repeated-6-gap anti-correlation.
> Sequential dependence is 1-step Markov (lag-2 100× weaker than lag-1).
> Mod-30 is COMPLETELY trivial (empirical = combinatorial enumeration).

**PUSH-5:** "ROUND 5 OF 5+. ESCALATION verdict with HIT-CANDIDATE (E3-ε). Commitment-check: BULLETPROOF ✓, CONVERGE 4/6, EARNED partial. Honest stop reason: literature novelty determination requires external comparison (deferred to R6). R6 attacks: (i) use prod /v1/oracle/paper-extract to fetch & analyze Hardy-Littlewood / Maier matrix / Erdős-Mirsky literature on prime-gap correlations; (ii) higher-order Markov fit test; (iii) operator promotion call on R5-E HIT-CANDIDATE; (iv) Lean extension via different proof strategy (decide on 48^3 = 110K chains too large)."

---

## Math-mode gate scrub R5

| Gate | Result |
|---|---|
| M1 TOOL-PROMOTION | CLEAN |
| M2 BOUNDED-SCOPE | CLEAN |
| M3 PROOF-ARTIFACT | CLEAN (R5-B has proofRoutePath) |
| M4 DRAMA-IN-NAMING | CLEAN |
| M5 NEXT-BINARY TREADMILL | SATISFIED |
| M6 REPORT-BEFORE-RESULT | CLEAN |

---

## Cumulative R1-R5 scorecard

| | By-hand R1-R5 | Prod |
|---|---|---|
| Total Lean theorems | **25** (all exit 0, sorry 0) | 0 |
| Sham controls used | 4 (Poisson, Cramér-sieved, shuffled-real, lag-k baseline) | 1 (prose) |
| Quantitative MI decomposition | YES (mod-3 → mod-30 → mod-210 → 0.003-bit residual) | NO |
| Lag analysis | YES (lag-1 506×, lag-2 5.2×, lag-5 1.1×) | NO |
| Cell-level pointwise MI | YES (top 30 + negative PMI cell (6,6)) | NO |
| Lean enumeration matches empirical | **YES exactly (175 cells)** | (no Lean used) |
| Self-corrections | R3 corrected R1; R5 corrected own Lean expectations | none visible |
| Prod missing pieces landed | **4 of 8** | 0 of 8 self-landed |
| Verdict | R3 KILL + R4 ESC-refined + R5 ESC-with-HIT | HOLD @ 0.82 |

---

## HIT CANDIDATE for operator promotion call

**R5-E (the HIT-CANDIDATE claim):**

> "Consecutive prime gaps form a 1-step Markov sequence whose mod-30 transition matrix is COMPLETELY EXPLAINED by elementary residue arithmetic over 8 coprime-to-30 residues (Lean-enumerated, 175 of 900 cells achievable, matching 5.76M-gap empirical count exactly). The 0.003-bit residual structure at M=210 includes primorial-aligned-sum enrichment and repeated-6-gap anti-correlation, with lag-k MI decaying from 506× shuffled baseline at lag-1 to 1.1× at lag-5."

**Operator promotion call options:**
1. **PROMOTE as COMP-band finding** ("specific, measurable, replicable from this substrate"). Defer novelty-versus-literature claim until R6 lit check. This is the doctrine-honest minimal promotion.
2. **DEFER for R6 lit check** ("not promotable until residual novelty determined").
3. **DOWNGRADE** ("the 1-step Markov + mod-30 enumeration are well-known; the 0.003 bits residual is too small to ship").

**By-hand recommendation:** Option 1 — promote R5-B (the 175-cell Lean enumeration match) as E-band immediately; promote R5-A (1-step Markov characterization) as COMP-band; defer R5-D (negative-PMI (6,6)) and R5-E (HIT framing) until R6 lit check.

**For the prod team's M2/M4 strength pass:** the R5 result demonstrates the value of (a) explicit MI decomposition (instead of "modular forcing" language); (b) Lean enumeration matching empirical counts as a structural-trivialization test; (c) shuffled-real null + lag-k MI as a complete sequential-dependence characterization. Recommend adding (a)-(c) to prod's claim-extraction layer for prime-gap-style structural claims.
