/-
  PrimeGapMod6.lean — Oracle by-hand Round 4, math-mode M3 verification.

  Extends the mod-3 structural-impossibility framework to mod 6.

  Primes > 3 are coprime to 6, so their residues mod 6 are in {1, 5}.
  Gap residues mod 6 ∈ {0, 2, 4}:
    1→1: gap ≡ 0 (mod 6)
    1→5: gap ≡ 4 (mod 6)
    5→1: gap ≡ 2 (mod 6)
    5→5: gap ≡ 0 (mod 6)

  THEOREM CLAIM: For three consecutive primes > 3 with residues (a, b, c) ∈ {1, 5}³,
  the gap-residue pair (g1 mod 6, g2 mod 6) = (gapRes(a,b), gapRes(b,c)) CANNOT
  equal (2, 2) or (4, 4).

  This formalizes the empirical Round 4 observation that the mod-6 transition
  matrix has these specific structural zeros, and machine-proves them by
  finite case analysis over the 8 valid 3-residue chains.

  Run:  lean PrimeGapMod6.lean
  No mathlib required.
-/

/-- Prime residue mod 6: for primes > 3, must be 1 or 5. -/
abbrev Res6 := Fin 6

/-- Primes > 3 have residue in {1, 5} mod 6. -/
def validPrimeRes6 (r : Res6) : Bool := r.val = 1 ∨ r.val = 5

/-- Gap-residue mod 6, computed from two prime residues. -/
def gapRes6 (a b : Res6) : Res6 :=
  ⟨(b.val + 6 - a.val) % 6, by omega⟩

/-- THEOREM 1 (mod 6): For valid prime residues (a, b, c) ∈ {1, 5}³, the
    (g1, g2) = (2, 2) pair is structurally impossible. -/
theorem mod6_two_two_impossible :
    ∀ (a b c : Res6),
      validPrimeRes6 a = true →
      validPrimeRes6 b = true →
      validPrimeRes6 c = true →
      ¬ (gapRes6 a b = ⟨2, by omega⟩ ∧ gapRes6 b c = ⟨2, by omega⟩) := by
  decide

/-- THEOREM 2 (mod 6): The (g1, g2) = (4, 4) pair is structurally impossible. -/
theorem mod6_four_four_impossible :
    ∀ (a b c : Res6),
      validPrimeRes6 a = true →
      validPrimeRes6 b = true →
      validPrimeRes6 c = true →
      ¬ (gapRes6 a b = ⟨4, by omega⟩ ∧ gapRes6 b c = ⟨4, by omega⟩) := by
  decide

/-- THEOREM 3 (mod 6): The gap-residue mod 6 is ALWAYS in {0, 2, 4}.
    (Trivially because primes > 3 are odd, so gaps are even.) -/
theorem mod6_gap_residue_in_evens :
    ∀ (a b : Res6),
      validPrimeRes6 a = true →
      validPrimeRes6 b = true →
      (gapRes6 a b).val % 2 = 0 := by
  decide

/-- THEOREM 4 (mod 6): For any 3-residue chain of primes > 3, the (g1, g2) pair
    is NEVER both odd (in {1, 3, 5}) — both are always even. -/
theorem mod6_gap_pair_both_even :
    ∀ (a b c : Res6),
      validPrimeRes6 a = true →
      validPrimeRes6 b = true →
      validPrimeRes6 c = true →
      (gapRes6 a b).val % 2 = 0 ∧ (gapRes6 b c).val % 2 = 0 := by
  decide

/-- BONUS: enumerate all 8 valid 3-residue chains and their (g1, g2) pairs mod 6. -/
def allMod6Chains : List ((Res6 × Res6 × Res6) × (Res6 × Res6)) :=
  let valid : List Res6 := [⟨1, by omega⟩, ⟨5, by omega⟩]
  valid.flatMap fun a => valid.flatMap fun b => valid.map fun c =>
    ((a, b, c), (gapRes6 a b, gapRes6 b c))

#eval IO.println s!"Mod-6: all 8 valid 3-residue chains for primes > 3"
#eval allMod6Chains.map fun ((a,b,c),(g1,g2)) =>
        s!"  a={a.val} b={b.val} c={c.val}  →  g1={g1.val} g2={g2.val}"

/-- Achievable (g1 mod 6, g2 mod 6) pairs — extracted from enumeration. -/
def achievedMod6Pairs : List (Res6 × Res6) :=
  (allMod6Chains.map (·.2)).eraseDups

#eval IO.println s!"Achievable (g1, g2) mod 6 pairs: {achievedMod6Pairs.length}"
#eval achievedMod6Pairs.map fun (g1, g2) => s!"  ({g1.val}, {g2.val})"

/-- VERIFICATION (computational): (2,2) and (4,4) are NOT in the achievable list. -/
def isForbiddenMod6 (g : Res6 × Res6) : Bool :=
  (g.1.val = 2 ∧ g.2.val = 2) ∨ (g.1.val = 4 ∧ g.2.val = 4)

theorem no_mod6_chain_produces_forbidden :
    ∀ p ∈ allMod6Chains, isForbiddenMod6 p.2 = false := by
  decide

#eval IO.println "════════ mod-6 (2,2) AND (4,4) STRUCTURAL ZEROS — PROVED ════════"
#eval IO.println ""
#eval IO.println "Interpretation:"
#eval IO.println "  Round 4 empirical: mod-6 transition matrix has structural zero"
#eval IO.println "  at the (2,2) and (4,4) cells across 5.76M prime gaps."
#eval IO.println "  This file PROVES the structural impossibility from elementary"
#eval IO.println "  residue arithmetic: primes > 3 in {1, 5} mod 6, gap-residue"
#eval IO.println "  pair (2, 2) or (4, 4) would force the third prime to a residue"
#eval IO.println "  divisible by 3, which is impossible for primes > 3."
#eval IO.println ""
#eval IO.println "This is the mod-6 analog of PrimeGapMod3.lean's mod-3 theorem."
#eval IO.println "Round 4 advances the structural-impossibility theory from mod-3 to mod-6."
