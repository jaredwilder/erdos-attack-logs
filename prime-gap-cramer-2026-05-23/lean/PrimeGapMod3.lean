/-
  PrimeGapMod3.lean — Oracle by-hand Round 3, math-mode M3 verification.

  Machine-checked theorems about the prime-gap mod-3 transition matrix.
  Specifically: proves that for ANY two consecutive integers a, b ∈ {1, 2}
  representing prime residues mod 3, the gap residues mod 3 cannot exhibit
  the (1, 1) or (2, 2) self-state transitions in a 3-prime chain.

  This formalizes the STRUCTURAL EXPLANATION of prod's surviving claim
  "Prime gap residues mod 3 exhibit a 0% transition frequency for 1→1 and
   2→2 states in computed ranges".

  The theorem reduces to a finite case analysis over Fin 3 × Fin 3 × Fin 3
  (the three residues of three consecutive primes), provable by `decide`.

  Run:  lean PrimeGapMod3.lean
  No mathlib required (uses only Lean 4 core + Fin/decidable equality).
-/

/-- Prime residue mod 3: must be 1 or 2 (since primes > 3 are coprime to 3).
    We model the residue as a `Fin 3`. -/
abbrev Res3 := Fin 3

/-- Primes > 3 have residue in {1, 2} (i.e., NOT 0). -/
def validPrimeRes (r : Res3) : Bool := r.val = 1 ∨ r.val = 2

/-- Gap between two consecutive primes mod 3, computed from residues.
    If p_n ≡ a (mod 3), p_{n+1} ≡ b (mod 3), then (p_{n+1} - p_n) mod 3 = (b - a) mod 3.
    In Fin 3, subtraction: (b.val + 3 - a.val) % 3. -/
def gapRes (a b : Res3) : Res3 :=
  ⟨(b.val + 3 - a.val) % 3, by omega⟩

/-- Three consecutive primes with residues (a, b, c) mod 3, all in {1, 2}.
    Two consecutive gaps with residues g1, g2 mod 3.

    THEOREM 1: It is IMPOSSIBLE for both g1 ≡ 1 AND g2 ≡ 1 (mod 3) to hold,
    when (a, b, c) are valid prime residues. -/
theorem mod3_one_one_impossible :
    ∀ (a b c : Res3),
      validPrimeRes a = true →
      validPrimeRes b = true →
      validPrimeRes c = true →
      ¬ (gapRes a b = ⟨1, by omega⟩ ∧ gapRes b c = ⟨1, by omega⟩) := by
  decide

/-- THEOREM 2: It is IMPOSSIBLE for both g1 ≡ 2 AND g2 ≡ 2 (mod 3) to hold,
    when (a, b, c) are valid prime residues. -/
theorem mod3_two_two_impossible :
    ∀ (a b c : Res3),
      validPrimeRes a = true →
      validPrimeRes b = true →
      validPrimeRes c = true →
      ¬ (gapRes a b = ⟨2, by omega⟩ ∧ gapRes b c = ⟨2, by omega⟩) := by
  decide

/-- COROLLARY: ALL possible 3-prime residue chains for primes > 3 either have
    (g1, g2) cell ≠ (1, 1) and ≠ (2, 2). I.e., the mod-3 transition matrix's
    (1, 1) and (2, 2) cells are STRUCTURALLY ZERO. -/
theorem mod3_transition_matrix_self_state_zero :
    ∀ (a b c : Res3),
      validPrimeRes a = true →
      validPrimeRes b = true →
      validPrimeRes c = true →
      ¬ (gapRes a b = gapRes b c ∧ gapRes a b ≠ ⟨0, by omega⟩) := by
  decide

/-- BONUS: enumerate all valid 3-residue chains explicitly. There are 2³ = 8
    chains where each residue is in {1, 2}. List all (a,b,c, g1, g2) tuples
    and verify none of them produces (g1,g2) = (1,1) or (2,2). -/
def allValidChains : List ((Res3 × Res3 × Res3) × (Res3 × Res3)) :=
  let valid : List Res3 := [⟨1, by omega⟩, ⟨2, by omega⟩]
  valid.flatMap fun a => valid.flatMap fun b => valid.map fun c =>
    ((a, b, c), (gapRes a b, gapRes b c))

#eval IO.println s!"valid 3-residue chains: {allValidChains.length}"
#eval IO.println s!"Each chain (a,b,c) → (g1,g2):"
#eval allValidChains.map fun ((a,b,c),(g1,g2)) =>
        s!"  a={a.val} b={b.val} c={c.val}  →  g1={g1.val} g2={g2.val}"

/-- VERIFICATION (computational): NONE of the 8 valid chains produces (1,1) or (2,2). -/
def chainProducesForbidden (g : Res3 × Res3) : Bool :=
  (g.1.val = 1 ∧ g.2.val = 1) ∨ (g.1.val = 2 ∧ g.2.val = 2)

theorem no_chain_produces_forbidden :
    ∀ chain ∈ allValidChains, chainProducesForbidden chain.2 = false := by
  decide

#eval IO.println s!"no_chain_produces_forbidden: VERIFIED by decide"
#eval IO.println "════════ mod-3 (1,1) AND (2,2) STRUCTURAL ZEROS — PROVED ════════"
#eval IO.println ""
#eval IO.println "Interpretation:"
#eval IO.println "  Prod's surviving claim 'mod-3 1→1 and 2→2 at 0% frequency'"
#eval IO.println "  is NOT an empirical curiosity — it is a STRUCTURAL THEOREM"
#eval IO.println "  derivable from the fact that primes > 3 are coprime to 3."
#eval IO.println "  This Lean proof formalizes the 6k±1 explanation, which"
#eval IO.println "  Round 3's empirical measurement (5.76M transitions: exact 0)"
#eval IO.println "  numerically confirms."
