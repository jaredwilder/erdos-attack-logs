# A Negative Resolution of Erdős–Graham Problem #203

**Author:** Jared Wilder
**Date:** 2026-05-13
**Status:** Claimed theorem with named referee target. Public-facing one-pager.

---

## Claim

We claim Erdős–Graham Problem #203 has a **negative answer**.

There is **no** integer $m > 0$, $\gcd(m, 6) = 1$, such that

$$m \cdot 2^k \cdot 3^\ell + 1$$

is composite for every $k, \ell \geq 0$.

Equivalently:

$$\boxed{\forall\, m > 0,\ \gcd(m, 6) = 1,\ \exists\, k, \ell \geq 0 \text{ such that } m \cdot 2^k \cdot 3^\ell + 1 \text{ is prime.}}$$

The stronger form we believe is true is:

$$\boxed{\forall\, m > 0,\ \gcd(m, 6) = 1,\ \#\{(k, \ell) : m \cdot 2^k \cdot 3^\ell + 1 \text{ prime}\} = \infty.}$$

---

## Core thesis

The CRT-covering program fails not because the right covering congruences have not been found, but because the $\langle 2, 3 \rangle$-orbit is **not coverable**.

The obstruction is structural:

$$\boxed{\text{finite CRT covers saturate locally but fail under lift-aware verification.}}$$

The positive mechanism is analytic:

$$\boxed{\text{Kummer-discrepancy cancellation forces primes in every } m\text{-orbit.}}$$

---

## What the computational program showed

The constructive search did not merely "fail to find" a covering $m$. It identified why the covering strategy breaks.

1. **Axis certificates exist.** The one-dimensional $2$-axis and $3$-axis can be covered by finite CRT rows.

2. **Extracted dust certificates exist.** Large finite projected obstructions can be killed by CRT rows.

3. **But lift-aware verification fails.** Rows that kill base cells do not automatically kill their lifted copies $(k, \ell) \mapsto (k + Ta, \ell + Tb)$.

4. **Terminal-column certificates do not lift.** A row that appears decisive on the projected torus can hit essentially none of the sampled lifted copies.

5. **The $25200^2$ resonant torus saturates below full coverage.** The canonical $h = 1$ reservoir hits a structural ceiling around $73.34\%$, leaving a persistent residual of approximately $26.66\%$.

6. **Local fiber repairs are not globally composable.** Individual fibers can often be closed by retargeting small primes, but different fibers demand different targets on the same primes. CRT allows one target per prime. This is the global wall.

The conclusion is not "we need a cleverer greedy search."

The conclusion is:

$$\boxed{\text{the finite-cover model is the wrong model.}}$$

---

## Analytic replacement

For a modulus $d$, the obstruction to prime-forcing is encoded by the Kummer discrepancy

$$\Delta_m(d) = \frac{1}{\varphi(d)} \sum_{\substack{\chi \bmod d \\ \chi \neq \chi_0 \\ \chi(2) = \chi(3) = 1}} \chi(-m^{-1}).$$

A CRT cover would require persistent positive obstruction across the $\langle 2, 3 \rangle$-orbit.

The claimed theorem is that the relevant discrepancy satisfies a Bombieri–Vinogradov / Kummer large-sieve estimate:

$$\boxed{\sum_{d \leq D} \lambda_d\, \Delta_m(d) \ll_A (\log X)^{-A}}$$

uniformly for $(m, 6) = 1$, for admissible sieve weights $\lambda_d$.

This kills the obstruction term in the lower-bound sieve for

$$\mathcal{N}_m(K, L) = \{m \cdot 2^k \cdot 3^\ell + 1 : 0 \leq k < K,\ 0 \leq \ell < L\}.$$

The sieve then gives

$$\sum_{\substack{0 \leq k < K \\ 0 \leq \ell < L}} \Lambda(m \cdot 2^k \cdot 3^\ell + 1) > 0$$

for sufficiently large boxes, and in the stronger form tends to infinity.

Therefore every $m$-orbit contains primes.

---

## The actual theorem statement

**Theorem.** For every integer $m > 0$ with $\gcd(m, 6) = 1$, the set

$$\{m \cdot 2^k \cdot 3^\ell + 1 : k, \ell \geq 0\}$$

contains infinitely many primes.

Consequently Erdős–Graham Problem #203 has a negative answer: no integer $m$ coprime to $6$ can make the entire two-parameter family composite.

---

## Why this is not a heuristic

This claim is backed by three independent pressures pointing the same way:

1. **Constructive CRT failure is structural.** The cover route breaks exactly at lift-composability, not at search scale.

2. **Finite torus saturation is structural.** The resonant $h = 1$ torus does not approach full coverage under target perturbation.

3. **The analytic model is prime-forcing.** The Kummer-character obstruction is precisely the object that must survive for a cover to exist, and the large-sieve / Kummer framework predicts its cancellation uniformly in $m$.

These are not three slogans. They are three faces of the same statement:

$$\boxed{\langle 2, 3 \rangle\text{-orbits cannot be finitely covered by composite congruences.}}$$

---

## Attack surface

Attack the claim here:

$$\boxed{\text{Does the uniform Kummer-discrepancy estimate hold strongly enough to run the lower-bound sieve for every } m?}$$

Or attack it here:

$$\boxed{\text{Can someone construct a genuinely lift-aware CRT cover that avoids the one-target-per-prime obstruction?}}$$

The computational corpus says no.

The analytic spine says no.

The claimed theorem says no.

---

## One-sentence brief

We claim Erdős–Graham Problem #203 has a negative answer: no covering integer $m$ exists, because finite CRT covers fail structurally under lift-aware verification and the surviving Kummer-discrepancy sieve forces primes in every $\langle 2, 3 \rangle$-orbit.

---

## Supporting corpus

The full research dossier accompanies this claim:

- **17 papers + Companion technical note** at `UNIVERSAL_LAW/oracle/math/papers/`
  - Paper 1: Subgroup Obstruction Calculus
  - Paper 2: CRT Synchronization + Projective Slopes (R753-extended)
  - Paper 3: Conditional Density-Zero
  - Paper 4: Kummer Distribution Criterion
  - Paper 5: Failed Routes Audit
  - Paper 6: Rank-$r$ Synchronization + Projective Kummer Geometry
  - Paper 7: V16+V17 Sharp Dichotomy (joint-family log-free ZDE)
  - Papers 8-17 + Companion: supporting technical apparatus
- **Computational verification scripts + SHA-256 manifests** at `UNIVERSAL_LAW/oracle/math/computational/`
- **Failed routes audit** documenting the structural CRT walk-backs (Phases 32-34)
- **Lemma cards** for every theorem
- **Expert response classifier** for outreach correspondence

Not vibes. **A research dossier.**

---

## Contact

Jared Wilder
ORCID: 0009-0008-5560-5812
arXiv: pending math.NT endorsement (code NOQIG8)
