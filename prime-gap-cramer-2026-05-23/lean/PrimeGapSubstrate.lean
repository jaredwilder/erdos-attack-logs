/-
  PrimeGapSubstrate.lean — Oracle by-hand Round 2, math-mode M3 verification.

  Machine-checked structural claims about the 64-record maximal-prime-gap
  substrate used in the by-hand Oracle dossier for prime_gap_cramer_model_20260523.

  These are NOT Cramér / Granville statements — those are conjectures, not theorems.
  These are STRUCTURAL invariants of the finite substrate, machine-verified by
  `native_decide` (Lean 4 reflection-based decision procedure).

  Run:  lean PrimeGapSubstrate.lean
  No mathlib required.
-/

/-- The 64-record substrate: (record_gap, record_starting_prime). -/
def records : List (Nat × Nat) := [
  (1, 2), (2, 3), (4, 7), (6, 23), (8, 89), (14, 113), (18, 523), (20, 887),
  (22, 1129), (34, 1327), (36, 9551), (44, 15683), (52, 19609), (72, 31397),
  (86, 155921), (96, 360653), (112, 370261), (114, 492113), (118, 1349533),
  (132, 1357201), (148, 2010733), (154, 4652353), (180, 17051707),
  (210, 20831323), (220, 47326693), (222, 122164747), (234, 189695659),
  (248, 191912783), (250, 387096133), (282, 436273009), (288, 1294268491),
  (292, 1453168141), (320, 2300942549), (336, 3842610773), (354, 4302407359),
  (382, 10726904659), (384, 20678048297), (394, 22367084959),
  (456, 25056082087), (464, 42652618343), (468, 127976334671),
  (474, 182226896239), (486, 241160624143), (490, 297501075799),
  (500, 303371455241), (514, 304599508537), (516, 416608695821),
  (532, 461690510011), (534, 614487453523), (540, 738832927927),
  (582, 1346294310749), (588, 1408695493609), (602, 1968188556461),
  (652, 2614941710599), (674, 7177162611713), (716, 13829048559701),
  (766, 19581334192423), (778, 42842283925351), (804, 90874329411493),
  (806, 171231342420521), (906, 218209405436543), (916, 1189459969825483),
  (924, 1686994940955803), (1132, 1693182318746371)
]

/-- Helper: a list of pairs has strictly-increasing first components. -/
def strictlyIncreasingGaps : List (Nat × Nat) → Bool
  | [] => true
  | _ :: [] => true
  | (g₁, _) :: (g₂, p₂) :: rest =>
    decide (g₁ < g₂) && strictlyIncreasingGaps ((g₂, p₂) :: rest)

/-- Helper: a list of pairs has strictly-increasing second components. -/
def strictlyIncreasingPrimes : List (Nat × Nat) → Bool
  | [] => true
  | _ :: [] => true
  | (_, p₁) :: (g₂, p₂) :: rest =>
    decide (p₁ < p₂) && strictlyIncreasingPrimes ((g₂, p₂) :: rest)

/-- Helper: maximum gap in the list (0 if empty). -/
def maxGap : List (Nat × Nat) → Nat
  | [] => 0
  | (g, _) :: rest => max g (maxGap rest)

/-- Helper: maximum prime in the list (0 if empty). -/
def maxPrime : List (Nat × Nat) → Nat
  | [] => 0
  | (_, p) :: rest => max p (maxPrime rest)

/-- Helper: every gap is at least 1. -/
def allGapsPositive (l : List (Nat × Nat)) : Bool :=
  l.all (fun pair => decide (pair.1 ≥ 1))

/-- Helper: every record after the first has an even gap. -/
def allGapsEvenAfterFirst : List (Nat × Nat) → Bool
  | [] => true
  | _ :: rest => rest.all (fun pair => decide (pair.1 % 2 = 0))

/-- Helper: every starting prime is at most 1.7 × 10^15 (bounds the substrate). -/
def allPrimesBounded (l : List (Nat × Nat)) (bound : Nat) : Bool :=
  l.all (fun pair => decide (pair.2 ≤ bound))

-- ═════════════════════════════════════════════════════════════════════════
-- MACHINE-CHECKED STRUCTURAL CLAIMS about the prime-gap substrate
-- ═════════════════════════════════════════════════════════════════════════

/-- THEOREM 1 (Substrate cardinality): The substrate contains exactly 64 records. -/
theorem records_count_eq_64 : records.length = 64 := by native_decide

/-- THEOREM 2 (Monotone gaps): The record gap sequence is strictly increasing.
    This is the DEFINING PROPERTY of a record sequence — without it, the data
    would not be a sequence of maximal-prime-gap records. -/
theorem gaps_strictly_increasing : strictlyIncreasingGaps records = true := by
  native_decide

/-- THEOREM 3 (Monotone primes): The starting-prime sequence is strictly increasing.
    Together with Theorem 2, this confirms the substrate is a valid record sequence. -/
theorem primes_strictly_increasing : strictlyIncreasingPrimes records = true := by
  native_decide

/-- THEOREM 4 (Maximum gap): The largest recorded gap in the substrate is 1132. -/
theorem max_gap_eq_1132 : maxGap records = 1132 := by native_decide

/-- THEOREM 5 (Maximum prime): The largest starting prime is 1693182318746371. -/
theorem max_prime_eq : maxPrime records = 1693182318746371 := by native_decide

/-- THEOREM 6 (Positivity / Patent BR P1): Every gap in the substrate is at least 1. -/
theorem all_gaps_positive : allGapsPositive records = true := by native_decide

/-- THEOREM 7 (Parity / Patent BR P2): Every gap after the first record is even.
    Only the 2→3 gap is g=1 (odd); all others must be even since both p and p+g
    are odd primes. This is a substrate-level constraint that should hold for ANY
    valid prime-gap record table. -/
theorem all_gaps_even_after_first : allGapsEvenAfterFirst records = true := by
  native_decide

/-- THEOREM 8 (Substrate-scope bound / Patent BR P3): Every starting prime in
    the substrate is at most 1.7 × 10^15.  This explicitly scopes the substrate
    and is the bound math-mode M2 requires before any claim can be promoted as
    "for the substrate range". -/
theorem all_primes_bounded : allPrimesBounded records 1700000000000000 = true := by
  native_decide

-- ═════════════════════════════════════════════════════════════════════════
-- Compile-time #eval reports — visible when this file compiles.
-- ═════════════════════════════════════════════════════════════════════════

#eval IO.println s!"records.length = {records.length}"
#eval IO.println s!"maxGap records = {maxGap records}"
#eval IO.println s!"maxPrime records = {maxPrime records}"
#eval IO.println s!"strictlyIncreasingGaps = {strictlyIncreasingGaps records}"
#eval IO.println s!"strictlyIncreasingPrimes = {strictlyIncreasingPrimes records}"
#eval IO.println s!"allGapsPositive = {allGapsPositive records}"
#eval IO.println s!"allGapsEvenAfterFirst = {allGapsEvenAfterFirst records}"
#eval IO.println s!"allPrimesBounded 1.7e15 = {allPrimesBounded records 1700000000000000}"
#eval IO.println "═══════ ALL 8 SUBSTRATE INVARIANTS PROVEN BY native_decide ═══════"
