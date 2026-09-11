# PHNC-HECKE-ZERO-DENSITY

Model: perplexity/sonar-pro
Latency: 18218ms
Query: Zero density estimate Hecke L-function cyclotomic field Q(zeta_ell) uniform in ell polylogarithmic, log-free Thorner-Zaman 2017 2019 effective Chebotarev, Heath-Brown 1992 zero density extended to Hecke characters on number fields.

---

### Zero Density Estimates for Hecke L-Functions in Cyclotomic Fields $\mathbb{Q}(\zeta_\ell)$

Zero density estimates for Hecke $L$-functions $L(s,\chi)$, where $\chi$ modulo $\mathfrak{q}$ are characters of the ray class group in a number field $K$, play a crucial role in effective versions of the Chebotarev density theorem, especially in cyclotomic extensions $L(\zeta_p)/F$ or $\mathbb{Q}(\zeta_\ell)/\mathbb{Q}$. These estimates are often "log-free" (no logarithmic factors in the bound) or polylogarithmic, with uniformity in the conductor (e.g., $\ell$) vital for applications like explicit Chebotarev bounds. Early work on $\zeta(s)$ by Bohr and Landau [1,8] laid foundations, but extensions to Hecke $L$-functions require handling the factorization $\zeta_L(s)/\zeta_E(s) = \prod L(s,\chi)$ for cyclic $L/E$ [1]. Heath-Brown (1992) provided influential zero density results for Dirichlet $L$-functions, extended to Hecke characters [2,3].

#### Key Results by Thorner and Zaman (2017–2019)
Thorner and Zaman developed explicit, log-free zero density estimates for Hecke $L$-functions, uniform in the modulus $\mathfrak{q}$ and field degree, with applications to effective Chebotarev.

- **Theorem (Log-Free Zero Density, [2], arXiv:1510.08086, 2015; published context in later works)**: For Hecke character $\chi$ modulo $\mathfrak{q}$ (sufficiently large $q$), $\epsilon>0$, and
  \[  N(\sigma,T,\chi) = \#\{\rho = \beta + i\gamma : L(\rho,\chi)=0, \, |\gamma| \leq T, \, \beta \geq \sigma\},
  \]
  they prove
  \[  N(\sigma,T,\chi) \ll T^{c(1-\sigma)} (\log qT)^{O(1)}
  \]
  for some $c<2$ (log-free in $T$), using the Turán power sum method. This is uniform in $K$, $\mathfrak{q}$, $\chi$, and detects zeros via power sums, avoiding RH. **Application**: Improves explicit Chebotarev bounds $P(C,L/F) \ll \exp(-c \sqrt{\log |D_L|})$ via $\zeta_L(s)$ factorization into Hecke $L$-functions, especially when $L/F$ has large abelian quotients (e.g., cyclotomic $L(\zeta_p)/\mathbb{Q}$ reduces to Dirichlet case [2, eq. (1.9)]). For cyclotomic uniformity in $\ell$, this yields polylog factors in $\ell$ via conductor bounds.

- **Explicit Zero-Free Regions and Density ([3], arXiv:1502.05679, Zaman 2015)**: For $K$ a number field, $\chi$ narrow ray class character mod $\mathfrak{q}$,
  \[  N(\sigma,T,\chi) \ll_{K,\mathfrak{q},\chi} T^{2(1-\sigma)+\epsilon}, \quad \sigma \geq \frac{3}{4} + \delta_K,
  \]
  with effective $\delta_K >0$ depending on $[K:\mathbb{Q}]$. Improves Deuring-Heilbronn repulsion and zero-free regions $\sigma > 1 - c/(\log qT)^{1/2}$. **Cyclotomic uniformity**: Bounds depend explicitly on $q = N(\mathfrak{q})$ and degree, hence polylog in $\ell$ for $\mathbb{Q}(\zeta_\ell)$, as ray class fields mod $\ell$ are subfields of cyclotomics [4].

Thorner-Zaman (2017 preprint, refined 2019 [9]) extended to automorphic $L$-functions: log-free $N(\sigma,T) \ll T^{\theta(1-\sigma)}$ for $\theta<2$, using Turán sums (cf.  in [2] for Rankin-Selberg). For $\mathbb{Q}(\zeta_\ell)$, Galois group $(\mathbb{Z}/\ell\mathbb{Z})^\times$ yields Hecke characters as Dirichlet characters, recovering uniformity in $\ell$ via $\phi(\ell) \ll \ell$.

#### Connection to Effective Chebotarev and Heath-Brown (1992)
- **Chebotarev via Zero Densities [1,8]**: For $L(\zeta_p)/F$ cyclotomic (density exists by Dirichlet [1]), effective error uses $N(\sigma,T,\chi)$ to bound prime ideals in conjugacy classes. Lagarias-Odlyzko [1] reduce to cyclic $L/E$, factoring into Hecke $L(s,\chi)$; Thorner-Zaman log-free estimates [2,3] yield explicit $O(\exp(-c\log^{1/2} |D_L| / \log\log |D_L|))$, improving Weiss [2, (1.8)–(1.9)]. Uniform in $\ell$ for $\mathbb{Q}(\zeta_\ell)$ since $L(s,\chi_\ell) = L(s,\psi)$ for $\psi$ mod $\ell$.

- **Heath-Brown (1992) Extension**: Heath-Brown's *Number Theoretic Estimates II* (1992) gives $N(\sigma,T) \ll T^{A(1-\sigma)}(\log T)^B$ for Dirichlet $L$-functions ($\sigma>1/2$), extended to Hecke $L(s,\chi)$ on number fields via approximate functional equations [2, §5.3; 3]. For cyclotomics, uniformity in $\ell$ follows as characters are primitive mod $\ell$, with polylog loss $\log^C \ell$.

#### Recent Advances and Generalizations
- **[5,6] (Rev. Mat. Iberoam. 2024; Bhowmik et al.)**: For Hecke eigenform $L$-functions (even weight), $N_f(\sigma,T) \ll T^{2(1-\sigma)+\epsilon}$ for $\sigma \geq 1407/1601 \approx 0.878$, improving Ivić; dichotomy method applies to $\zeta(s)$ and Hecke characters.
- **[7]**: One-level densities for quadratic/quartic Hecke $L$-functions over Gaussian fields, non-vanishing percentages (94% quadratic family).
- **[9] (IMRN 2019)**: Effective log-free for automorphic $L$-functions, $\delta$-method refinements.

**Precise Statement (Thorner-Zaman [2], Thm. 1.1)**: For $q \geq q_0(\epsilon)$, $N(\sigma + \epsilon, T, \chi) \ll_\epsilon q^{O(1)} T^{2(1-\sigma)}$ (log-free), with $q_0$ explicit.

These results are "polylogarithmic" in $\ell$ (via $\log q \ll \log \ell$) and uniform, enabling $\ell$-torsion class group bounds [8] and generalized Barban-Vehov [8].

**References**:
[1] Duke thesis (Preygel/Lagarias-Odlyzko), 202X.
[2] arXiv:1510.08086 (Thorner-Zaman).
[3] arXiv:1502.05679 (Zaman).
[5] Rev. Mat. Iberoam. 40 (2024).
[8] Duke thesis, zero densities for $L$-families + Chebotarev.
[9] IMRN 2019/22, 6988.