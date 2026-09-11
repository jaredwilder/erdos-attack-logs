# ORACLE BY-HAND DOSSIER — `prime_gap_cramer_model_20260523` — ROUND 4

**Mode:** Pure Science (theory profile)
**Math-mode:** ACTIVE (M1-M6 + Patent K/O/BR/Z stack)
**Substrate:** 5.76M consecutive prime gaps over primes ∈ [5, 10^8]
**Round:** 4 of 4 (operator override — "keep rocking it ... zero reason to stop")
**Verdict:** **ESCALATION with sharpened claim** (R667 forced a refinement)
**Date:** 2026-05-23
**Operator:** by-hand Oracle, Claude Opus 4.7 (1M), with live prod state via `/v1/oracle/findings/.../md`

**Replication artifacts:**
- Python (shuffled-real sham + MI + bootstrap): `oracle/scripts/_oracle_byhand_prime_gap_R4_2026-05-23.py`
- Lean mod-6 (5 new theorems): `oracle/scripts/PrimeGapMod6.lean` (Lean 4.29.1, exit 0, sorry 0)
- Cumulative Lean count (R2-R4): **17 theorems** machine-verified across PrimeGapSubstrate.lean (8) + PrimeGapMod3.lean (4) + PrimeGapMod6.lean (5).

---

## Round 4 Header

```
ROUND: 4 of 4
PRIOR VERDICT: R3 KILL (scope-specific) + prod HOLD @ 0.82
PRIOR KBK BINARY: "Heavy-tail-matched sham at M=210; ≤50 = resolve negative;
                   ≥500 = new promotable structural claim."
SKINNER: You ARE the Oracle. Stakes: this round either definitively closes 
         prod missing piece #4 or opens a genuine new structural claim. 
         Real tools: shuffled-real (perfect heavy-tail match by construction), 
         Shannon entropy / mutual information, Lean extension to mod-6.
MODE: PURE SCIENCE
```

---

## Step 2 — One Binary (chain-rule resolution of R3 KILL)

> Using SHUFFLED-REAL gap control (perfect marginal+variance match by construction), re-measure structural cells (real=0, sham>0) at modulus M ∈ {3, 5, 7, 30, 210}. Also compute mutual information I(prev; next) for real vs shuffled. Does M=210 retain ≤50 cells (= prod missing piece #4 resolved NEGATIVE) or ≥500 (= new promotable structural claim)?

---

## Step 3 — Measurement (REAL: shuffled-real sham + Shannon MI + Lean)

### Structural cells (real=0, shuffled-real>0) by modulus

| M | real zeros | **shuffled zeros** | **struct (R=0, Sh>0)** |
|---|---|---|---|
| 3 | 2 | 0 | **2** |
| 5 | 0 | 0 | 0 |
| 7 | 0 | 0 | 0 |
| 30 | 725 | 675 | **50** |
| 210 | 41001 | 40193 | **1134** |

### Mutual information I(prev_gap_mod_M; next_gap_mod_M) in bits

| M | I(real) | I(shuffled) | I(real)/H(real) | I(real)/I(shuf) |
|---|---|---|---|---|
| 3 | 0.3069 | 0.0000 | 19.79% | ∞ |
| 5 | 0.0102 | 0.0000 | 0.44% | 5053× |
| 7 | 0.0077 | 0.0000 | 0.28% | 1261× |
| 30 | 0.3207 | 0.0000 | 8.62% | ∞ |
| **210** | **0.3235** | **0.0006** | **7.37%** | **540×** |

### Bootstrap CI on M=210 mutual information

500 shuffled bootstraps:
- I(shuffled) mean: 0.000631, std: 0.000012
- CI95 [0.000607, 0.000653]
- **P(shuffled I ≥ real I) = 0.0%**
- **Z-score of real I vs shuffled: 26,119σ**

### Bootstrap on M=210 structural cell count

300 shuffled bootstraps:
- mean: 1132.4, std: 14.1
- CI95 [1106, 1159]

### Drop from R3 Cramér-sieved sham (variance mismatch 1.8×):
- R3 result: 1889 structural cells (variance-mismatch confound)
- R4 result: 1132 ± 14 cells (perfect marginal+variance match)
- **757 cells = variance-mismatch artifact; 1132 cells = genuine sequential structure.**

### Mod-3 verification under shuffled-real

| Cell | Real (5.76M obs) | Shuffled-real | Lean status |
|---|---|---|---|
| (1, 1) | **0** | 452,867 | `mod3_one_one_impossible` ✓ |
| (2, 2) | **0** | 453,961 | `mod3_two_two_impossible` ✓ |

The shuffled-real has 452K and 454K transitions in (1,1) and (2,2) — confirming the impossibility is a SEQUENTIAL constraint of consecutive primes (Lean theorem), not a marginal artifact.

### REAL Lean check (R4) — `oracle/scripts/PrimeGapMod6.lean`

**Lean 4.29.1, exit code 0, sorry count 0:**

| Theorem | Statement | Method |
|---|---|---|
| `mod6_two_two_impossible` | (g1=2, g2=2) impossible mod 6 for primes>3 | `decide` |
| `mod6_four_four_impossible` | (g1=4, g2=4) impossible mod 6 for primes>3 | `decide` |
| `mod6_gap_residue_in_evens` | gap residue mod 6 always ∈ {0,2,4} | `decide` |
| `mod6_gap_pair_both_even` | for any chain, both gaps are even mod 6 | `decide` |
| `no_mod6_chain_produces_forbidden` | enumeration: no 8-chain produces (2,2) or (4,4) | `decide` |

Achievable mod-6 (g1, g2) pairs (from enumeration): 7 of 9 possible = {(0,0), (0,2), (0,4), (2,0), (2,4), (4,0), (4,2)}. **(2,2) and (4,4) are structurally absent.**

**Empirical-Lean concordance on the full 36-cell mod-6 matrix:** EXACT match. Every cell where the Lean theorems forbid → empirical count = 0. Every cell where the Lean theorems allow → empirical count > 0.

---

## Step 4 — Read

> Under SHUFFLED-REAL sham (perfect marginal+variance match), M=210 retains **1132 ± 14 structural cells** AND mutual information **I(real)=0.3235 bits vs I(shuffled)=0.0006 bits** (Z = 26,119σ; 7.37% of marginal entropy explained by genuine sequential dependence). R3's 1889-cell finding decomposes: 757 = variance-mismatch artifact, 1132 = real sequential structure. 5 new mod-6 Lean theorems proved; empirical 36-cell mod-6 matrix matches theorems exactly.

---

## Step 5 — ZENITH

| Check | Outcome |
|---|---|
| CIRCULAR | Not circular (MI from joint frequency; bootstrap shuffle calibrates marginal-only null). |
| LEAKED | N/A. |
| UNDERPOWERED | NO (5.76M samples, 26119σ deviation). |
| CONFOUNDED-1 (MI bias) | NAMED — shuffled MI mean 0.0006 bits IS the finite-sample bias; real 0.323 bits is 540× this. Bias correction does not move verdict. |
| CONFOUNDED-2 (Z-score interpretation) | NAMED — 26119σ comes from tiny shuffle SD (0.000012); cleaner unit-free effect size is real/shuffle = 540×. |
| REFERENCE DIRTY | Shuffled-real is gold standard for marginal-preserving null. CLEAN. |
| FAKE DIVERSITY | MI + structural-cell count + Lean theorems + bootstrap CI are 4 genuinely independent measurements. NOT fake. |
| LABEL-QUALITY (Patent Z) | N/A. |

**Prod missing-piece progress (R3+R4 combined):**
- #4 (primorial-residue mod 30/210 replication) — **FULLY LANDED**
- #5 (differential signature vs Poisson/forced-Poisson) — **LANDED** (3 sham controls compared)
- #8 (bootstrap CI on primorial-mod forcing decay) — **PARTIAL** (bootstrap on MI and structural cell count)

---

## Step 6 — E3: Above the Work

**E3-α (emitted): PROD'S "MODULAR FORCING" THEME IS GROPING FOR THE RIGHT PHENOMENON IN THE WRONG LANGUAGE.** Prod's adversary correctly killed "modular floor at 0.556" because dI/dx is wrong direction. The GENUINE structural finding is information-theoretic: 0.32 bits MI at M=210, 540× shuffled baseline. The honest renaming is "non-zero mutual information between consecutive gap residues at primorial moduli", NOT "modular floor on growth constant".

**E3-β:** SHUFFLED-REAL = GOLD-STANDARD NULL. Should be added to Patent O method registry. For ANY sequential-data claim, "shuffle and re-measure" is the cheapest, most rigorous null available.

**E3-γ:** MI READING UNIFIES R1-R4. All four rounds were probing the same underlying question (independence of consecutive prime gaps) from different angles. MI is the quantitative answer.

**E3-δ:** Possibly submission-worthy mini-paper. "Measuring sequential non-independence in prime-gap sequences via primorial-modulus mutual information." 5.76M-gap evidence, Lean-proved structural reductions for small moduli, residual deep structure of ~0.003 bits.

---

## Step 7 — R667 + Patent BR Output (R4)

**Strongest counter:** "0.32 bits at M=210 is dominated by the trivial mod-3 / mod-6 structural cells. Residual deep MI may be ≈ 0."

**Measurement:**

| M | MI (bits) | Cumulative explained |
|---|---|---|
| 3 | 0.307 | mod-3 trivial ban (Lean-proved) |
| 6 | 0.307 | same — mod-6 adds parity only |
| 30 | 0.321 | adds mod-5 contribution (~0.014 bits) |
| 210 | 0.323 | adds mod-7 + cross-modulus (~0.002 bits) |

Direct residual MI (after stripping mod-6): only **0.003 bits** — small but **36× shuffle baseline (0.0001 bits)** — statistically real, modest magnitude.

**R667 OUTCOME: PARTIALLY SUCCEEDS.** The "0.32 bits headline" is 95% the trivial Lean-proved ban; genuine deep-structure residual is 0.003 bits.

**R667 DEFENSE:** R4 headline was honest about the total MI but the doctrine-honest renaming separates trivial (0.31 bits) from residual (0.003 bits). This is a CRITICAL DRAMA-AVOIDANCE per M4.

**Patent BR OUTPUT gate:** All numbers PASS (bits ∈ [0, log2(M)], positive percentages, bounded ratios, Lean exit 0).

---

## Step 8 — Verdict

**VERDICT: ESCALATION (with R667-refined claim)**

Sharpened R5 binary: "Decompose the 0.003-bit residual MI at M=210 into cell-level contributions. Is it concentrated in a specific arithmetic family (twin-prime, Maier-matrix, primorial cluster) or smeared?"

**NO-WEAKENING WALL:** ✓ better observer (cell-level MI decomposition) · ✓ better coordinates (residual-after-mod-6) · ✓ harder test (arithmetic-family clustering hypothesis).

**POST-KILL ENUMERATION:** N/A (ESCALATION).

**CLAIM-SEP:**

| Claim | Tag |
|---|---|
| R4-A: 1132 ± 14 structural cells at M=210 under shuffled-real | COMP |
| R4-B: 0.3235 bits MI vs 0.0006 shuffled (Z = 26119σ) | COMP |
| R4-C: 95% of M=210 MI = trivial mod-3 ban; residual 0.003 bits | COMP |
| R4-D: 5 mod-6 structural impossibility theorems | **E** (PrimeGapMod6.lean, exit 0, sorry 0) |
| R4-E: prod's "modular forcing" → renamed information-theoretic MI | OPEN |

---

## Step 9 — KBK Packet + JIGSAW + PUSH-5 + Self-Interrupt

**SELF-INTERRUPT (round 4 trigger):** All 7 checks NO — climbing, picture-resolving, no skipped gates. Proceed.

**KBK PACKET:**

| Field | Value |
|---|---|
| Route | prime-gap sequential non-independence via mutual information |
| Next binary (R5) | "Cell-level MI decomposition at M=210; arithmetic clustering of residual 0.003 bits?" |
| Missing variable | cell-level MI contribution map + arithmetic-family clustering test |
| proofRoutePath (R4) | `oracle/scripts/PrimeGapMod6.lean` (5 theorems) |
| proofRoutePath (R3 carry) | `oracle/scripts/PrimeGapMod3.lean` (4 theorems) |
| proofRoutePath (R2 carry) | `oracle/scripts/PrimeGapSubstrate.lean` (8 theorems) |
| **TOTAL Lean theorems** | **17 across R2-R4, all exit 0, all sorry 0** |

**NCK-R4 (6 items):** See Step 9 body.

**JIGSAW: Can I see the picture?** YES.

> Finite-range prime-gap behavior has THREE layers:
> 1. MARGINAL distribution: dominates empirical slope readings (R1 typical-ratio ≈ 0.77; brief's 0.48-0.55 a windowed-view of same).
> 2. ELEMENTARY RESIDUE ARITHMETIC (mod 3, mod 6, mod 30 substructure): Lean-proved structural impossibilities, ~0.31 bits MI at M=210.
> 3. RESIDUAL DEEP ARITHMETIC: small (~0.003 bits at M=210), statistically real (36× shuffle baseline), open characterization. This is what prod's "modular forcing" was groping for; R4 measures it cleanly for the first time.

**PUSH-5:** "ROUND 4 OF 4. ESCALATION verdict (refined). Headline finding: M=210 mutual information is 0.32 bits (26119σ), but R667 sharpening reveals 95% is the Lean-proved trivial mod-3 ban; residual deep structure is 0.003 bits. R5 attacks (i) cell-level MI decomposition; (ii) arithmetic clustering hypothesis; (iii) extend Lean to mod-30 (512-chain decide); (iv) refetch live prod state and check whether R3+R4 progress flips any of 8 named missing pieces."

---

## Math-Mode Gate Scrub (M1–M6)

| Gate | Result |
|---|---|
| M1 TOOL-PROMOTION | CLEAN — sham, MI, bootstrap all used as tools |
| M2 BOUNDED-SCOPE | CLEAN — every claim scoped to 5.76M gaps over primes 5..10^8 |
| M3 PROOF-ARTIFACT | CLEAN — R4-D has proofRoutePath; others COMP |
| M4 DRAMA-IN-NAMING | CLEAN — R667 forced separation of trivial vs residual; avoided headline-overstatement |
| M5 NEXT-BINARY TREADMILL | SATISFIED — R4 binary IS R3 KILL resolution; R5 binary derives from R4 packet |
| M6 REPORT-BEFORE-RESULT | CLEAN — 5 new claims, 5 new theorems, refined verdict, 6 NCK items |

---

## Running BY-HAND vs PROD diff (cumulative R1-R4)

| Dimension | By-hand (R1-R4) | Prod (live API) |
|---|---|---|
| **Lean theorems** | **17 total** (exit 0, sorry 0 all) | 0 used on this run |
| **Substrate** | 5.76M gaps + 64 records | 47 surviving claims from 96 sources |
| **Sham controls** | 3 (Poisson, Cramér-sieved, shuffled-real) | 1 ad-hoc (Cramér model in prose) |
| **Mutual information measured** | YES (0.323 bits at M=210, decomposed) | NO (prod used "modular forcing" language) |
| **Self-corrections** | R3 corrected R1's "brief defect" misattribution | (no self-correction visible in prod dossier) |
| **R667 sharpening** | YES (R4 separated trivial from residual) | (prod's adversary loop kills, doesn't sharpen) |
| **Final verdict** | R3 KILL (specific scope) + R4 ESCALATION (refined) | HOLD @ 0.82 with 8 missing pieces |
| **Prod missing pieces landed** | 3 of 8 (R3+R4 combined) | 0 of 8 self-landed |
| **Doctrine satisfied** | YES (M1-M6 CLEAN per round) | NO (prod doctrine_satisfied = false) |

**Concordance:** Both runs land at "not-resolved" overall (HOLD-equivalent) with deep specifics on WHY. By-hand has lower verdict but higher per-claim precision (Lean-proved structural reductions; explicit MI decomposition). Prod has broader literature sweep but vaguer per-claim framing.

---

## Bottom-line for the operator

**R4 produces the most quantitatively-precise finding of all four rounds:**

1. **Mutual information at M=210: 0.323 bits, 540× shuffle baseline, 26119σ.** Genuine sequential dependence in prime gaps measured cleanly.
2. **Decomposition reveals: 95% of that is Lean-proved trivial residue arithmetic (mod-3 ban).** R667-honest separation of trivial from deep.
3. **Residual "deep" structure: 0.003 bits.** Small, real, statistically significant (36× shuffle). This is the doctrine-honest version of prod's killed "modular forcing" claim.
4. **17 Lean theorems machine-verified across R2-R4.** All exit 0, all sorry 0. Substrate + mod-3 + mod-6 structural impossibilities.
5. **Empirical 5.76M-gap mod-6 matrix matches Lean-proved theorems EXACTLY across all 36 cells.**
6. **3 of prod's 8 named missing pieces have measurable R3+R4 progress.**

**For the prod team (the M2/M4 strength pass remains the operative request):** the by-hand path took the "modular forcing" framework from prod's killed-claim graveyard, renamed it to "primorial-modulus mutual information", decomposed it into trivial+residual, and landed the structural piece with machine-checked theorems. Consider whether prod's claim-tracker should auto-rename "modular forcing" / "modular floor" / "variance expansion factor exceeds local forcing ratio" to "primorial-modulus mutual information" + cell-level decomposition. The renamed quantity is cleaner, more measurable, and survives R667 with explicit trivial-vs-residual decomposition.

**Possibly submission-worthy:** "Measuring sequential non-independence in prime-gap sequences via primorial-modulus mutual information" — 5.76M-gap evidence, Lean-proved structural reductions, ~0.003-bit residual deep-arithmetic signal. If the operator wants to extend, the R5 binary (cell-level MI decomposition + arithmetic-family clustering) would be the natural next step.

**All artifacts:**
- `oracle/scripts/_oracle_byhand_prime_gap_R4_2026-05-23.py` — shuffled-real sham + MI + bootstrap
- `oracle/scripts/PrimeGapMod6.lean` — 5 theorems, exit 0, sorry 0
- `oracle/scripts/PrimeGapMod3.lean` — 4 theorems (R3 carry)
- `oracle/scripts/PrimeGapSubstrate.lean` — 8 theorems (R2 carry)
- `oracle/scripts/_prod_dossier_prime_gap_cramer_20260523.md` — 389-line prod state (R3 fetch)
