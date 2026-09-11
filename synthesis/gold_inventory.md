# EG203 CORPUS — SINGLE SOURCE OF TRUTH

**Date:** 2026-05-21
**Supersedes:** the 2026-05-13 `gold_inventory.md` (preserved in git history).
**Compiled by:** Claude (Opus 4.7), after (a) reading all 17 papers + the companion
note in full, (b) standing up a Lean 4 + Mathlib project and machine-checking the
finite core, (c) reading the synthesis / recovered / EG411 documents.

**Purpose.** One honest reference document to review the corpus against. Where this
document and a paper disagree, treat the disagreement as a finding to resolve.

---

## 0. Verification tiers

Every claim sits in exactly one tier. Do not collapse them.

- **Tier 0 — MACHINE-VERIFIED.** Proved in Lean 4 + Mathlib, `sorry`-free,
  `#print axioms` shows only `[propext, Classical.choice, Quot.sound]`,
  reproducible by `lake build`. **The only tier with verification independent of
  the author and of any LLM.**
- **Tier 1 — STRUCTURALLY READ.** An LLM (me) read the full proof and found no
  error on a careful structural read. This is **not** refereeing and **not**
  machine-checking. Fairly reliable for elementary finite algebra; **not reliable**
  for deep analytic number theory — see §9.
- **Tier 2 — CLAIMED.** Asserted in a paper; not independently checked.
- **Tier 3 — CONDITIONAL / OPEN.** Explicitly depends on an unproved hypothesis.

"Certified" in the old gold_inventory meant *Oracle-swarm-audited* = Tier 2.
It does not mean verified.

---

## 1. Honest headline

- **Erdős–Graham #203 is NOT solved.** Every analytic paper says so explicitly.
- **Erdős #411 is NOT solved.** The EG411 documents say so explicitly.
- **Machine-verified (Tier 0): 6 theorems** — the finite moment laws, an abstract
  Size-5 kernel, and `ord_three_ge_three` (the first EG203 number-theory
  instantiation lemma; build confirmed 2026-05-21, axiom-clean).
- Genuine content: (a) a body of **correct elementary-to-moderate finite algebra**;
  (b) an **honest reconnaissance** of the analytic problem EG203 reduces to.
- The hard open problem is **PHNC** (prime Hecke non-concentration) in the
  high-ℓ seam, equivalently **BKLS**. Open. The corpus does not close it and
  does not claim to.
- The papers themselves are disciplined and honest. The over-claiming in this
  corpus lives in *other* documents (`EG203_GUN_TO_HEAD_COMMITMENT`, the
  public "negative resolution" draft, `erdos.txt`, "SOLVED-CERTIFICATE"
  filenames) — **not in the papers.** Those documents should be retired.

---

## 2. Tier 0 — MACHINE-VERIFIED

Lean project: `UNIVERSAL_LAW/oracle/math/EG203Formal/` (Lean 4.29.1 + Mathlib).
Reproduce: `lake build` of `EG203Formal.MomentLaws`, `.Size5`, and `.OrderFacts`.

| Theorem | File | Statement | Axioms |
|---|---|---|---|
| `sum_delta_eq_zero` | MomentLaws.lean | ∑ Δ = 0 (R701 eq 4) | clean |
| `sum_delta_sq` | MomentLaws.lean | ∑ Δ² = 1/\|S\| − 1/\|α\| (eq 5) | clean |
| `mean_delta_sq` | MomentLaws.lean | averaged form (eq 6) | clean |
| `sum_delta_mul_delta_eq_zero` | MomentLaws.lean | cross-moment = 0 (eq 7) | clean |
| `size5_abstract` | Size5.lean | order≥3 + values 3/4/5 unique + ∑1/o≥1 ⟹ ≥5 | clean |
| `ord_three_ge_three` | OrderFacts.lean | orderOf(3:ZMod p) ≥ 3 for p≠2,3 | clean |

These are abstract kernels. The EG203-specific *instantiation* (that `⟨2,3⟩⊆(ℤ/d)ˣ`
plugs into the moment laws; that `orderOf(3:ZMod p)` satisfies the Size-5
hypotheses) is only partly done. Numerical pre-checks: `moment_laws_numeric_check.py`,
`size5_numeric_check.py` (both pass — checks, not proofs).

---

## 3. Tier 1 — THE 17 PAPERS + COMPANION

Status below is my **structural read of the full `.tex`** (Tier 1, not Tier 0).

| # | Title (short) | Character | Honest status |
|---|---|---|---|
| 1 | Subgroup obstruction calculus | finite algebra | Correct elementary group theory. Thms 1 & 4 = the Tier-0 moment laws. Honest abstract ("no prime-distribution theorem used"). Modest, real. |
| 2 | CRT synchronization + projective slopes | finite algebra | Correct elementary algebra (CRT, discrete logs, 2×2 det criterion). Worked finite examples (d=95 etc.). Honest. |
| 3 | Density-zero Kummer obstruction schema | conditional schema | **Explicitly a "theorem schema," not a theorem** — depends on a Pappalardi-type hypothesis + an unspecified sieve. Says so in its own §"Honest status." NOT submission-ready. |
| 4 | Kummer distribution criterion | conditional architecture | "Assume 4 hypotheses ⟹ EG203." An architecture document, not a result. Honest claim-separation table; "Full #203 — not claimed." |
| 5 | Failed-routes PHNC audit | audit | Honest expository audit of why BFI / Plünnecke–Ruzsa / Chebotarev don't close the seam. Correct. Fine as a note. |
| 6 | Rank-r synchronization + projective Kummer geometry | finite algebra | Correct elementary algebra (rank-r CRT, rank-nullity, Kummer independence by valuations, Hensel lifting). "Full proofs" companion to Paper 2. Honest. |
| 7 | Exact distribution / matroid / lifting addenda | finite algebra | Correct elementary results (CRT Poisson-binomial + Erdős–Kac, Kummer matroid, generalized Wieferich, Parseval, Tate-module rank-nullity). An addendum. Honest. |
| 8 | Kummer-Fourier collision variance | finite algebra | **Kills a false linear formula of the program** and proves the correct Plancherel identity. Correct. Self-correcting. |
| 9 | Kummer cut-gap bounds | finite algebra | Correct elementary algebra (−log Fourier products, cut/gap). Honest ("dependency class E"). |
| 10 | Kummer row-balance + Chebotarev–matroid link | mixed | Fixed-ℓ results **unconditional** (Chebotarev for a fixed field is a theorem). High-ℓ explicitly **conditional** (stated as a Hypothesis). Honest. |
| 11 | PHNC → angular collision bridge | conditional | Conditional on PHNC. Correct cosine-gap lemma. Honest ("does not prove PHNC"). |
| 12 | Kummer-Fourier smoothing / KRWS | finite probability | Correct finite probability/Fourier. **Kills a route** (affine-hyperplane trap; Bernoulli-extremal kill). Self-correcting. |
| 13 | Diagonal barrier in Kummer large sieve | finite algebra | **Kills Paper 4's arbitrary-coefficient large-sieve hypothesis** and proves the exact identity. Self-correcting. |
| 14 | Bad-character sparsity + PHNC barrier | finite algebra + barrier | Correct elementary content (power-stability, mean-square). Honest "barrier, not a proof." |
| 15 | Discriminant barrier + bilinear equivalence | analytic | Substantive. The "discriminant barrier" is a **method-relative barrier formatted as a `\begin{theorem}`** — rigor overstated; one proof step is a "a more refined inequality yields…" hand-wave. The bilinear equivalence is honestly conditional (gaps G1, G2 named). **Flags its own unverified citations** in the bibliography. |
| 16 | Localizing the high-ℓ obstruction | analytic | Most sophisticated — Arthur–Clozel automorphic induction, Iwasawa theory, Spiegelungssatz. Honest ("locating, not solving"; GRH bridge labeled conditional; unconditional result honestly stated as one factor of ℓ short of PHNC). **Invokes deep machinery I cannot certify by a structural read** — see §9. |
| 17 | Sharp dichotomy at ℓ log ℓ ≍ log Q | analytic | "Unlock" half (ℓ ≤ log Q/log log Q): a fairly direct Thorner–Zaman consequence **if the cited TZ form holds** — the paper itself admits citations were "synthesized from proof structure rather than line-by-line verified." "JANG no-go" half: a **method-relative obstruction argument formatted as a `\begin{theorem}`** — rigor overstated. |
| C | Companion: Γ-fiber local density | finite algebra | The R682–R690 lemmas; core = the Tier-0 moment laws. Self-corrects (R700 audit). Its "BV-Kummer theorem" honestly flags the hard gate (BKLS-style cancellation) as open. |

**Grouping.**
- **Correct elementary finite algebra (Tier 1, modest, real):** 1, 2, 6, 7, 8, 9, 12, 13, 14, C. Papers 8, 12, 13 + the companion's R700 audit each *correct an earlier error of the program* — a healthy sign, the opposite of hiding gaps.
- **Honest conditional / schema / audit (not results):** 3, 4, 5, 10, 11.
- **Analytic, honest but not journal-grade theorems:** 15, 16, 17.

---

## 4. Tier 2 — EG411 (`UNIVERSAL_LAW/oracle/ERDOS_411_*`)

Computational lab-notebook (runs R632–R650). Erdős #411 is **not solved**; the r=2
case is not solved. R646 is an ECPP-certified counterexample **to the program's
own proposed gate** (the "direct Cambie gate"), not to a published conjecture.
**The EG411 `results/` artifacts — including the R646 ECPP certificate output —
are not present in the repo;** only the input scripts are. As it stands, R646 is
not reproducible from the repo.

---

## 5. What is NOT proven

- Erdős–Graham #203 (full problem, and the r=2 / negative-resolution form).
- Erdős #411 (and its r=2 case).
- **PHNC** in the high-ℓ seam `(log Q)^{1-ε} < ℓ ≤ (log Q)^B` — the genuine open problem.
- **BKLS** / the uniform Kummer Bombieri–Vinogradov estimate `∑_d λ_d Δ_m(d) ≪ (log Q)^{-A}`.
  The corpus has only the trivial triangle bound, which is *insufficient* — this is
  stated in the corpus's own `recovered/latest.txt`.

---

## 6. Honest publishable subset

- **The finite-algebra calculus** (papers 1, 2, 6, and the correct parts of 7–9, 12–14)
  consolidated into **one** paper, after a literature/novelty check by a number
  theorist — much of it is standard technique (CRT independence, finite Fourier,
  matroid rank-nullity); the framing/application may or may not be novel.
- **Paper 5** as a short audit note.
- Papers 15–17 are **research-reconnaissance notes**, not journal theorems, and
  should be presented as such if presented at all.
- The corpus is **badly over-fragmented**: 17 papers + companion where ~3 would do.
- Do **not** submit anything as a "resolution" or "negative resolution" of #203.

---

## 7. Errors caught and corrected

- **My own (2026-05-21):** I claimed the synchronization-defect bound `κ(d) ≥ 2^{r-1}`
  was false, citing `d=385` (κ=2). **Wrong** — that lemma (companion, "Claude-2-torsion")
  is stated for *local-full* primes (both 2 and 3 primitive roots); 385's factor 7 is
  not local-full, so 385 is outside the hypothesis. The properly-hypothesised lemma is
  correct (the corpus's own R700 check confirms it). Retracted.
- **Program self-corrections (healthy):** Paper 8 kills a false linear collision
  formula; Paper 13 kills Paper 4's arbitrary-coefficient large sieve; Paper 12
  kills the deterministic-smoothing route; companion R700 kills a false
  "local-full ⟹ global-full" claim.

---

## 8. Reproduction

- Lean: `cd EG203Formal && lake build EG203Formal.MomentLaws` / `.Size5`. Clean
  build + `#print axioms` with no `sorryAx` = verified.
- Numerics: `python moment_laws_numeric_check.py`, `python size5_numeric_check.py`.

---

## 9. What has NOT been independently verified (limits of this review)

This document is Tier-1 for the papers — a structural read by an LLM, not refereeing.
Specifically **unverified**:

1. **The deep analytic machinery in papers 15, 16, 17** — Arthur–Clozel induction,
   Iwasawa main conjecture usage, Bushnell–Henniart pair conductors, the exact form
   of the Thorner–Zaman log-free ZDE. A structural read cannot certify these; a real
   analytic number theorist must check them. Papers 16 and 17 also contain
   citations the papers themselves flag as not line-by-line verified.
2. **Novelty / priority** of the elementary results — whether the subgroup-obstruction
   calculus is genuinely new or repackages folklore. Needs a literature check.
3. **The EG411 R646 ECPP certificate** — the certifying artifacts are not in the repo.
4. **`swarm/`, `recovered/`, `_archive/`** — process artifacts; not read for this review.
5. The Lean Tier-0 results are verified; their EG203-specific *instantiation* is not
   yet complete.
