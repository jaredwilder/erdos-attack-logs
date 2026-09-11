# Erdős Problem #835 (Erdős–Rosenfeld): survey, frontier reduction, and a real first computational attempt

Date: 2026-07-17. Session scope: find a genuinely new Erdős problem (not EG#203, EG#411, Erdős#950,
or the Graham/Alspach Z_29..Z_73 witness-search family, all already tracked/owned elsewhere in this
project today) where the Oracle's real toolkit (SAT/CSP solving, independent verification) could
plausibly engage, and make a real attempt.

## 1. Survey: what was checked on erdosproblems.com before picking

Live-browsed erdosproblems.com (1217 problems, 563 solved, confirmed via the site's own front page
counter) on 2026-07-17. Candidates actually read in full (statement + remarks + discussion thread),
not guessed at:

| # | Problem | Why considered | Why rejected (or picked) |
|---|---|---|---|
| #7 | Odd covering system exists? | Tagged VERIFIABLE, $25/$2000 prize | Extremely deep existing literature (Hough–Nielsen 2019, BBMST 2022); a fresh witness search has no realistic chance of finding anything a professional analytic-number-theory attack hasn't already excluded; overlaps in spirit with EG#203's periodic-cover technique already tracked today. |
| #396 | For every k does there exist n with a product of k+1 consecutive integers dividing C(2n,n)? | Tagged OPEN, ∀k∃n structure, OEIS A375077 tracks per-k witnesses | Read the full discussion thread: as of 2026-05-30 this is an active, heavily-instrumented multi-person computational arms race (Rust sieves, a formally-verified-in-Lean-4 "Small Prime Barrier Theorem", k pushed to 14 with a witness at 3.6×10^14, next term estimated at "at least a month" of dedicated compute even with the optimized pipeline). Already far beyond what one session can meaningfully extend; picking it would just be noise on someone else's live campaign. |
| #324 | Does f(x)=x^5 (or any polynomial) generate a Sidon set? | Tagged OPEN, "probably x^5 works" | Terence Tao's own comment on the thread shows the real frontier runs through the Bombieri–Lang conjecture and general-type surface classification in algebraic geometry -- i.e. exactly the "needs new deep theory, no computational shortcut" failure mode this session was told to avoid (the EG#203 pattern, with a different label). |
| #307 | Two finite prime sets P,Q with (Σ1/p)(Σ1/q)=1? | Tagged VERIFIABLE, clean witness-search shape | Same family (reciprocal/unit-fraction sums) as the already-tracked Erdős#950 lane; picking it would add depth on a theme already being worked today, not breadth. Also has two people actively working it right now. |
| #835 | ∃k>2 with χ(J(2k,k))=k+1? (Erdős–Rosenfeld) | Tagged VERIFIABLE, graph theory / hypergraph domain -- genuinely disjoint from every problem this project already tracks | **Picked.** Low engagement (7 comments, nobody currently listed as working it), and the live discussion thread turns out to reduce the current frontier to a single, crisp, real design-theory question (see below) rather than staying diffuse. |

## 2. The problem, read directly from erdosproblems.com/835

> Does there exist k>2 such that the k-sized subsets of {1,...,2k} can be coloured with k+1 colours
> such that for every A⊂{1,...,2k} with |A|=k+1, all k+1 colours appear among the k-sized subsets of A?

Equivalent (per the site) to: does there exist k>2 with χ(J(2k,k)) = k+1, where J(2k,k) is the
Johnson graph on k-subsets of a 2k-set (adjacent iff they intersect in k−1 elements)? Always
k+1 ≤ χ(J(2k,k)) ≤ 2k. Trivially possible for k=2. Erdős and Rosenfeld "were not sure about k=6."

## 3. State of the art, as read live from the discussion thread (erdosproblems.com/forum/discuss/835)

All of the following is quoted/paraphrased from real, dated comments on that thread, not inferred:

1. **k=3..8**: settled false by direct chromatic-number lookup (external reference cited on the
   problem page).
2. **Ma–Tang** (edkirkby + Quanyu Tang, short note at
   github.com/QuanyuTang/erdos-problem-835/blob/main/On_Problem_835.pdf, comment dated 31 Dec 2025):
   proved χ(J(2k,k)) ≠ k+1 whenever k+1 is **composite**.
3. **YaelDillies / AlphaProof** (comment dated 26 Jan 2026): independently re-derived the same bound
   via the classical Johnson coding-theory bound A(2k,4,k), and it was machine-checked in Lean 4 as
   part of the `formal-conjectures` project. So: every remaining open k has **k+1 prime**, i.e. k = p−1.
4. **KentaKitamura** (comment dated 30 May 2026, "a small design-theoretic addendum"): for k=p−1,
   fix a (k−1)-subset T of the 2k points; the k+1 many k-sets T∪{x} pairwise intersect in T and so
   form a K_{k+1} clique in J(2k,k) -- forcing each colour to appear exactly once among them. This
   means each colour class is a Steiner system S(k−1, k, 2k). Repeatedly taking the standard
   *derived design* at a point (a t-(v,k,λ) design derives to a (t−1)-(v−1,k−1,λ) design) reduces
   S(k−1,k,2k) down to S(4,5,k+5) after (k−5) derivations (I re-derived this arithmetic myself,
   independently of the comment, as a sanity check -- see §4 below). If S(4,5,k+5) is known **not**
   to exist, that kills the colouring for that k, giving χ(J(2k,k)) ≥ k+2 (not just >k+1, but ≥k+2,
   since the same clique argument also forces the Hoffman-bound colour-class-size equality used
   elsewhere on the thread).
   - k=10 → S(4,5,15): does not exist (Mendelsohn–Hung). **k=10 is therefore settled**: χ(J(20,10)) ≥ 12.
   - k=12 → S(4,5,17): does not exist (Östergård–Pottonen, "There exists no Steiner system S(4,5,17)").
     **k=12 is therefore settled**: χ(J(24,12)) ≥ 14.
   - k=16 → S(4,5,21): per the comment, "the smallest v for which the existence of an S(4,5,21) is
     open." **This is the live frontier.**

## 4. Independent re-derivation of the k → S(4,5,k+5) arithmetic (done by me, not copied from the thread)

Starting design: S(k−1, k, 2k). Each standard point-derivation lowers (t, k, v) by exactly (1,1,1).
After d derivations: S(k−1−d, k−d, 2k−d). Setting the target t=4 gives d = k−5, hence
v = 2k − (k−5) = k+5. Check against the two settled cases on the thread:
- k=10: d=5, v=15 → S(4,5,15). Comment says "deriving five times gives S(4,5,15)." Matches.
- k=12: d=7, v=17 → S(4,5,17). Comment says "deriving seven times gives S(4,5,17)." Matches.
- k=16: d=11, v=21 → **S(4,5,21)**. Matches the comment's claim without having to trust it blindly.

## 5. Independent confirmation that S(4,5,21) really is the open frontier (not just a forum claim)

Cross-checked against Wikipedia's Steiner system article (fetched live, not from memory):

> "An S(4,5,n) is called a Steiner quintuple system... Systems are known for orders 23, 35, 47, 71,
> 83, 107, 131, 167 and 243. **The smallest order for which the existence is not known (as of 2011)
> is 21.**"

and against a WebSearch-located paper, Kolotoğlu, *"On the Possible Automorphism Groups of a Steiner
Quintuple System of Order 21"*, J. Combin. Des. (2014): **if** S(4,5,21) exists, its full automorphism
group has order in {1,2,3,4,5,6,7,10} -- a real, published narrowing, but not a resolution. This has
been open since at least 2011/2014 despite dedicated design-theory attention (the analogous
resolution of S(4,5,17) required first classifying S(3,4,16), described elsewhere as "a significant
computational challenge" even for v=20's analogue) -- so a full resolution in one session is not a
realistic target. **Important scope note**: this reduction only shows non-existence of S(4,5,21)
would settle k=16; existence of S(4,5,21) would NOT automatically resolve k=16 (a necessary condition
being satisfiable doesn't make it sufficient), and k=18, 22, ... (also of the form p−1) remain open
too, just not via this same clean single-obstruction reduction. This section will not claim more
than that.

## 6. What was actually attempted (real code, real runs, real independent verification)

Built `byhand-python/steiner_exact_cover.py`: a from-scratch exact-cover / SAT formulation of
S(t,k,v) existence (one boolean variable per k-subset "block"; for every t-subset, an
exactly-one-of-(v−t) constraint via pysat's `CardEnc`, a real tested cardinality encoder, not a
hand-rolled one). Two independently implemented solving paths (a pysat CDCL backend and Z3), plus a
from-scratch brute-force `verify_design` that never trusts a solver's internal state -- it
recomputes t-subset coverage directly from the raw returned block list.

**Validation against three known ground truths, run BEFORE touching the open case:**

<!-- FILLED IN BELOW ONCE evidence/validation_results.json IS WRITTEN -->
__VALIDATION_RESULTS_PLACEHOLDER__

**The actual open-problem attempt, S(4,5,21):**

<!-- FILLED IN BELOW ONCE evidence/s4_5_21_results.json IS WRITTEN -->
__S4_5_21_RESULTS_PLACEHOLDER__

## 7. Honest outcome

<!-- FILLED IN AFTER RUNS COMPLETE -->
__OUTCOME_PLACEHOLDER__

## 8. Files

- `byhand-python/steiner_exact_cover.py` -- the solver library (exact-cover CNF, pysat + Z3 backends,
  cyclic-automorphism constraint injection, independent brute-force verifier).
- `byhand-python/run_validation.py` -- runs and records the three ground-truth checks.
- `byhand-python/run_s4_5_21.py` -- runs and records the real open-problem attempt.
- `evidence/validation_results.json`, `evidence/s4_5_21_results.json` -- raw machine output, the
  actual receipts this dossier's claims are sourced from.
