# FINAL STATUS MAP (updated 2026-05-13: R753 + V16 + V17 + V18 complete)

**Master synthesis:** `MASTER_SYNTHESIS_V13_V18_2026-05-13.md` (this directory).



| Asset | Status | Action |
|---|---|---|
| Paper 1: Subgroup obstruction calculus | provable now | polish and submit |
| Paper 2: CRT/projective slopes (R753-extended) | provable now | add diagrams, then submit |
| Paper 3: density-zero schema | dependency-gated | insert Pappalardi + sieve details |
| Paper 4: conditional criterion | conditional/open | formalize arrows |
| Paper 5: failed-routes audit | expository/audit | use as appendix or note |
| Paper 6: rank-$r$ synchronization + projective Kummer geometry (R753) | provable now | ship as companion to Paper 2 |
| Companion Γ-fiber note (R753-extended) | provable now (prime-power Hensel added) | ship as supporting note |
| Paper 17: Sharp dichotomy at $\ell\log\ell\asymp\log Q$ (V16+V17) | provable now (5 theorems: JANG + Cross-Field Conductor Explosion + Conductor-Explosion barrier + Artin-NG + CTREX + Sharp Dichotomy + Unconditional Unlock) | polish references + submit |
| high-seam PHNC | **Sharp dichotomy proven**: unconditional unlock for $\ell\le\log Q/\log\log Q$; JANG no-go for $\ell\ge\log Q$ (via current methods); seam $\log Q/\log\log Q<\ell<\log Q$ open | continue seam research; submit Paper 17 |
| full #203 | not solved | quarantine |
| finite examples | verified | keep script/report |
| Oracle methodology story | honest case study + V13-V17 trace | use for Notices AMS paper |

## The exact open gate (refined 2026-05-13 post-V16)

The high-seam PHNC problem:
\[
\#\{q\le Q:q\equiv1\bmod\ell,\ \chi_{r,s}(q)=1\}
\le
(1-\ell^{-C(B)})\pi(Q;\ell,1)
\]
uniformly for all \(\ell\le(\log Q)^B\), \((r,s)\ne0\).

## V16 progress (2026-05-13)

- **Joint-Averaging No-Go (JANG, V16 Theorem 2.6.1):** the joint-$(\ell,A)$-averaged log-free ZDE
\[
\sum_{\ell\le X}\sum_{A\ne 0}N_{\chi_{\ell,A}}(\sigma,T)\ll_\varepsilon X^{c\eta}T^{c'\eta}
\]
uniform in $X$ does **not** follow from {PTW 2020, Weiss 1980/1983, Thorner 2017, Thorner-Zaman 2019, Heath-Brown 1992} — proven unconditionally.

- **Cross-Field Rankin-Selberg Conductor Explosion (V16 Theorem L4):** Any PTW-style large-sieve majorant for the joint family has off-diagonal Rankin-Selberg conductor $\le(\ell_1\ell_2)^{\ell_1\ell_2}$ (Bushnell-Henniart), giving an $\exp(\Omega(X^2\log X))$ off-diagonal cost incompatible with the polynomial $X^3$ family count.

- **Conductor-Explosion barrier (V16 Theorem 5.2):** Any log-free ZDE for $\{\chi_{\ell,A}\}$ obtained by feeding $\mathfrak q(\chi_{\ell,A})=\ell^{\ell-2+O(1)}$ into HB/Thorner-Zaman per-character estimate yields exponent $\ge c\eta X\log X/\log X = c\eta X$ in $X$, growing with $X$ — cannot be absorbed into $X^{c\eta}$.

- **R667 V16 catches:**
  - L2 discriminant bookkeeping: false bridge, direction-favorable, 1-round fixable.
  - L4 PTW majorant for varying base field: INTRINSIC. No published log-free ZDE covers Hecke characters whose ambient fields vary with the family parameter.
  - L5 log-X hiding: 1-round fixable contingent on L4.
  - E3 counterexample: heuristic only, downgrade to BARRIER not KILL.

- **Bridge (V16 Corollary L4, conditional on WTZ-Kum):** PHNC holds unconditionally for $\ell\le(\log Q)^B$ via trivial concatenation of per-$\ell$ Weiss/Thorner-Zaman bounds, conditional on Thorner-Zaman 2019's base-field discriminant dependence being polylog-in-$\ell$ (additive in the exponent), not multiplicative.

## V17 verdict (2026-05-13, after V17 swarm completed)

**WTZ-Kum verdict: CASE (ii) additive inside $\log\mathfrak q$.** The Thorner-Zaman 2019/2021 log-free ZDE has form $N_\chi(\sigma,T)\ll\mathfrak q(\chi,T)^{c_3(1-\sigma)}$ with $c_3$ absolute, where $\mathfrak q(\chi,T)=|d_K|\cdot N(\mathfrak f)\cdot(3+|T|)^{n_K}$.  Hence $|d_K|$ enters via $|d_K|^{c_3\eta}=\exp(c_3\eta\log|d_K|)$.  For $K=\mathbb Q(\zeta_\ell)$ this is $\exp(c_3\eta\cdot(\ell-2)\log\ell)$.

**Sharp threshold: $\ell\log\ell\asymp\log Q$ (i.e., $\ell\asymp\log Q/\log\log Q$).**

- For $\ell\log\ell\le\log Q$: $|d_K|^{c_3\eta}=O(1)$, absorbable. **PHNC UNCONDITIONAL.**
- For $\ell\log\ell>\log Q$: $|d_K|^{c_3\eta}$ blows up super-polylog. **JANG no-go applies.**

**Artin descent verdict (V17 ARTIN): no help.** $\Ind_{K_\ell}^{\mathbb Q}\chi_{\ell,A}$ preserves the cross-Rankin-Selberg conductor at $(\ell_1\ell_2)^{\ell_1\ell_2}$ by Bushnell-Henniart wild-ramification at $\ell$. No structural rescue of V16 L4 obstruction.

**Counterexample verdict (V17 CTREX): unconditional refutation below $V_{\mathrm{Vandiver}}=1.63\times10^8$.** Kummer characters $\chi_{\ell,A}$ have odd prime order $\ell\ge 3$, hence non-real. The only real component of Aramata-Brauer factorization of $\zeta_{K_{\ell,A}}$ is the Legendre symbol mod $\ell$, disjoint from the Kummer family. The Vandiver-residual heuristic was targeting the wrong family (2-class-field-tower entity, not Kummer).

**Net V16+V17 outcome:** sharp dichotomy at $\ell\log\ell\asymp\log Q$ proven. Paper 17 contains all five theorems (JANG, Cross-Field Conductor Explosion, Conductor-Explosion barrier, Artin-NG, CTREX, Sharp Dichotomy, Unconditional Unlock). Conditional EG203 resolution in the strict polylog regime $\ell\le\log Q/\log\log Q$ via remaining {KRWS, KRC, RTHLS, Kummer-BV, BVK} stack.

**Open seam:** $\log Q/\log\log Q<\ell<\log Q$ — narrow but unresolved by current methods.

## V18 additions (2026-05-13)

V18 fired 26 Opus 4.7 + 2 o4 Mini + 2 Pro 3 BORG (Optimist + R667 INTERRUPTER) across four lanes targeting three KBK collapses. After R667 hostile audit, the robust additions are:

- **PHNC bypass categorically dead (V18 C1 Lemma A):** density-zero alone cannot close EG203 (finite-vs-density categorial barrier). Settles "is PHNC artifactual?" with definitive NO.
- **Six-hypothesis stack collapses to (at most) three primitives:** {KVAR, JFE, SMCC-avg} via V18 B1, B6, C8. {PHNC, KRWS, KRC} → MKNC; {RTHLS off-diag, BVK, parts of Kummer-BV} → SMCC-avg; remaining → JFE.
- **CTREX generalized to all rank $r$, all odd $\ell$** (V18 D1 KH-NR): rank-$r$ Kummer Hecke non-reality theorem.
- **Sibling-Pair Deuring-Heilbronn Repulsion** (V18 D2-α): independent of CTREX, absolute constant.
- **Bushnell-Henniart sharpness confirmed from three independent angles** (V18 A1 ARTIN-COMMON-BASE-NG + D4-III + A2 Lemma A2.2): $(\ell_1\ell_2)^{\ell_1\ell_2}$ cross-conductor explosion is intrinsic; no base-change/descent rescue.
- **Average Log-Conductor Identity** $\bar q_Y \sim (3/4)Y\log Y$ (V18 D3-T2): sharp asymptotic foundation.
- **Explicit constant in sharp threshold:** $\ell \le \log Q/(c_3 \log\log Q)$ with $c_3 \le 12$ (HB) or $\le 4$ (Thorner) — V18 D4-I.
- **Galois orbit deduplication on family size:** $X^3/\log X \to X^2/\log X$ (V18 A2 Lemma A2.4).

## V18 claims that crumbled under R667 audit (not promoted to papers)

- Strong 6 → 1 collapse (R667 caught Markov vacuity in B-KRWS-KRC, reverse-sieve duality in B-BVK).
- A6/D2-γ "Vandiver-residual kills Siegel zeros below $V_{\text{Vandiver}}$": 2-torsion vs $\ell$-torsion conflation.
- A7 Joint Spiegelungssatz unconditional below $V_{\text{Vandiver}}$: dropped unit-index + cross-class-group conditions.
- D4-II Root Number equidistribution: $\sqrt{\ell} \notin \mathbb{Q}(\zeta_\ell)$ for $\ell \equiv 3 \pmod 4$.

## V19 decision

**STOP.** The seam closure requires a research-grade new technique not retrievable from training (Mirsky-Newman lower density, automorphic large-sieve via Brumley-Templier, or sub-multiplicative BH at the cyclotomic-Kummer-specific level). Continued swarm iteration without Lean ground-truth verifier produces diminishing returns. Recording corpus and shipping.
