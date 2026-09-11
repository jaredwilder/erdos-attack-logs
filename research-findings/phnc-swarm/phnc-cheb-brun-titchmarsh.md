# PHNC-CHEB-BRUN-TITCHMARSH

Model: perplexity/sonar-pro
Latency: 19664ms
Query: Chebotarev Brun-Titchmarsh theorem fixed-radical Kummer extensions Q(zeta_ell, theta^{1/ell}) uniform in ell degree polylogarithmic. Latest unconditional results 2020-2026, particularly for relative cyclic extensions of degree ell over cyclotomic base, with explicit constants polynomial in ell.

---

### Latest Unconditional Chebotarev Brun-Titchmarsh Results for Kummer and Cyclotomic Extensions (2020–2026)

No papers from 2020–2026 directly address a Chebotarev Brun-Titchmarsh theorem **uniform in \(\ell\)** (polylogarithmic or polynomial dependence) specifically for **fixed-radical Kummer extensions** \( \mathbb{Q}(\zeta_\ell, \theta^{1/\ell}) / \mathbb{Q}(\zeta_\ell) \) (relative cyclic degree-\(\ell\) over cyclotomic base) with explicit constants polynomial in \(\ell\). Such uniformity remains open in the literature, as Kummer extensions over cyclotomic fields introduce ramification at \(\ell\) and non-abelian global structure, complicating sieve methods and zero-density estimates.

However, the closest unconditional results (post-2020) provide **abelian** or **general Galois** Chebotarev BT bounds with explicit constants, often reducing to cyclotomic cases or handling relative abelian extensions. These achieve **polylogarithmic uniformity** in conductor/discriminant when the base is \(\mathbb{Q}\) or prime-power cyclotomic, but dependencies grow superpolynomially in relative degree \(\ell\) for non-abelian cases. Key papers:

#### 1. **Hu–Iyer–Shashkov (2022/2023): Explicit Modular Forms Approach, Abelian Focus**
   - **arXiv:2208.10459** [math.NT] (Aug 2022); slides [3] confirm 2023 version.
   - **Theorem 1.1** (explicit Chebotarev BT variant): For Galois \(L/\mathbb{Q}\) with group \(G\), conjugacy class \(C \subseteq G\),
     \[     \pi_C(x, L/\mathbb{Q}) \leq \frac{2023 |C|}{|G|} \frac{x}{\log x}, \quad x \geq e^{e^{16}}.
     \]
     - Uniform in \(D_L\) (discriminant) up to the \(e^{e^{16}}\) threshold; polylog-effective via Hecke \(L\)-functions and Selberg sieve.
     - **Section 3**: Reduces general case to **abelian extensions** via fixed subfields. Proves **Theorem 3.1** (abelian BT):
       \[       \pi_{aH}(x, L/\mathbb{Q}) \ll \frac{|aH|}{|H|} \frac{x}{\log x}, \quad x \gg X_0(L/\mathbb{Q}),
       \]
       where \(H \leq G\) abelian, \(aH\) coset, and \(X_0\) polylog in \([L:\mathbb{Q}]\), \(D_L\).
     - **Relevance to query**: Applies to **relative cyclic \(\ell\)-extensions** \(L/K\) with \(K = \mathbb{Q}(\zeta_\ell)\), as \(L/K\) abelian implies \(L/\mathbb{Q}\) metabelian. Section 6 uses sieve on \(\pi_{aH}(x, L/K)\); Section 7 bounds prime ideals in residue classes modulo \(m\) (Kummer-like). Constants polynomial in fixed parameters, but \(X_0 \gg \exp(\mathrm{polylog}(\ell))\) implicitly via Hecke characters. No explicit \(\ell\)-polynomial constants, but best explicit threshold to date.
     - **Cyclotomic reduction**: When \(L/\mathbb{Q}\) cyclotomic (e.g., \(\mathbb{Q}(\zeta_{\ell^k})\)), recovers Dirichlet BT with \(x \gg e^{e^{16}}\), uniform in \(\phi(\ell^k)\).

#### 2. **Thorner–Zaman (2017, but Cited/Improved in 2022 Works)**
   - Published **IMRN 2018** [4]: arXiv precursor ~2017.
   - **Theorem 1.1**: For \(L/F\) Galois (general number fields),
     \[     \pi_C(x, L/F) \ll_{F} \frac{|C|}{|G|} \frac{x}{\log x}, \quad x \gg D_K^{164} Q^{123} [K:\mathbb{Q}]^{68[K:\mathbb{Q}]} + \cdots,
     \]
     where \(D_K\) discriminant, \(Q\) conductor parameter; full bound in [4, p. 4995].
   - **Relevance**: Handles **relative extensions** \(L/K\) with \(K = \mathbb{Q}(\zeta_\ell)\); uniformity polynomial in fixed \([K:\mathbb{Q}] = \phi(\ell)\), but explodes as \(\exp([K:\mathbb{Q}]^{14{,}000})\) in relative degree. Cited in [2] as baseline; Hu–Iyer–Shashkov improve explicitness for abelian/relative cyclic cases.

#### 3. **Debaene (2017): Explicit Ideal Counting, Abelian Subgroups**
   - **arXiv:1611.10103v2** [1] (Mar 2017).
   - **Theorem 1**: For Galois \(L/\mathbb{Q}\), \(G = \mathrm{Gal}(L/\mathbb{Q})\), conjugacy \(C \subseteq G\), **abelian \(H \leq G\) with \(H \cap C \neq \emptyset\)**,
     \[     \#\{ \mathfrak{p} \subset \mathcal{O}_L : N\mathfrak{p} \leq x, \, \mathrm{Frob}_\mathfrak{p} \in C \} \ll \frac{|C|}{|G|} \frac{x}{\log(x/\kappa_K)},
     \]
     where \(\kappa_K = \mathrm{Res}_{s=1} \zeta_K(s)\).
   - **Relevance**: Directly bounds **relative abelian extensions** over cyclotomic \(K\) (take \(H = \mathrm{Gal}(L/K)\)); uniform in \(\kappa_K \asymp \phi(\ell) \log^\ell \ell\) for \(K = \mathbb{Q}(\zeta_\ell)\). Polylog in \(\ell\) for fixed relative degree, but query seeks varying \(\ell\).

#### 4. **Unified CDT (2019): General Bounds, Cyclotomic Reductions**
   - **Algebra & Number Theory 13(5), 1039–1103 (2019)** [5,6,10].
   - **Theorem 1.4**: Unconditional BT analogue for \(\pi_C(x, L/F)\),
     \[     \pi_C(x, L/F) \leq 2 \frac{|C|}{|G|} \frac{x}{\log x}, \quad x \gg (\log D_L [K:\mathbb{Q}] Q |G|)^{O(1)},
     \]
     uniform in \(D_K, [K:\mathbb{Q}], Q, x\).
   - **Relevance**: Explicitly notes **cyclotomic case** \(L/\mathbb{Q}\) recovers prime number theorem in APs (p. 1040); subtle for **all Galois \(L/F\)** including relative cyclic over cyclotomic \(F = \mathbb{Q}(\zeta_\ell)\). Polylog uniformity, but pre-2020.

**Gaps and Outlook**: Post-2020 works [2,3] push explicitness via modular forms/sieves, optimal for **abelian relative extensions** (covering cyclic \(\ell\)-Kummer over cyclotomic base), with thresholds like \(e^{e^{16}}\) (polylog in \(\ell\)). Full non-abelian Kummer \(\mathbb{Q}(\zeta_\ell, \theta^{1/\ell})/\mathbb{Q}\) lacks \(\ell\)-polynomial constants unconditionally; GRH versions (e.g., [1, Theorem 1 GRH]) give \(\ll_\ell x / \log^2 x\). No 2024–2026 arXiv hits match exactly (as of May 2026). For latest, check Thorner/Zaman follow-ups or Iyer's ongoing modular methods.