# SARNAK-PHNC

Model: anthropic/claude-opus-4.7
Latency: 39837ms
Chars: 7412

---

# Sarnak's Attempt on PHNC via Expanders and Random-Walk Disjointness

Let me try to do this honestly. I will tell you where my machinery bites, and where it does not.

## 1. The setup I actually want

Fix $B$, let $\ell \leq (\log Q)^B$ be an odd prime, and $\theta = 2^r 3^s$ with $(r,s) \neq 0$ in $\mathbb{F}_\ell^2$. Write
$$N(Q,\ell) = \#\{q \leq Q : q \text{ prime}, q \equiv 1 \bmod \ell\},$$
$$N_\theta(Q,\ell) = \#\{q \in N(Q,\ell) : \theta \in (\mathbb{F}_q^*)^\ell\}.$$

The Kummer character $\chi = \chi_{\ell,\theta}$ is a primitive character of $\mathrm{Gal}(L_{\ell,\theta}/\mathbb{Q}(\zeta_\ell))$ of order $\ell$. Then
$$N_\theta(Q,\ell) = \frac{1}{\ell}\sum_{j=0}^{\ell-1}\sum_{q \in N(Q,\ell)} \chi(q)^j = \frac{N(Q,\ell)}{\ell} + \frac{1}{\ell}\sum_{j=1}^{\ell-1} S_j(Q),$$
where $S_j(Q) = \sum_{q \leq Q, q \equiv 1(\ell)} \chi^j(q)$. PHNC is equivalent to
$$\Big|\sum_{j=1}^{\ell-1} S_j(Q)\Big| \leq (\ell-1) N(Q,\ell)\big(1 - \ell^{-C-1}\big) \cdot \ell \quad(\text{after rearrangement}),$$
i.e., it suffices to show **some** $S_j(Q)$ has cancellation of size $\ell^{-C} N(Q,\ell)$ for **at least one** $j$, uniformly in the polylog regime. This is the weakest possible non-trivial Kummer bound.

## 2. The random walk I would build

Let $\mathcal{P}_\ell(Q) = \{q \leq Q^{1/T} : q \equiv 1\bmod \ell\}$ for $T$ a large constant, and form the multiplicative groupoid generated inside $(\mathbb{Z}/\ell)^\times \times \mathrm{Gal}(L_{\ell,\theta}/\mathbb{Q})$ by Frobenii at $q \in \mathcal{P}_\ell(Q)$. The Cayley-Schreier graph $\mathcal{G}_\ell$ on the Kummer quotient $G_\ell = \mathrm{Gal}(L_{\ell,\theta}/\mathbb{Q}(\zeta_\ell)) \cong \mathbb{Z}/\ell$, with generators given by $\{\mathrm{Frob}_q\}$, is the natural object.

What I genuinely have, unconditionally:

**(A) Bourgain–Gamburd–Sarnak expansion** for $\mathrm{SL}_2(\mathbb{F}_\ell)$-quotients gives spectral gap $\geq \ell^{-\eta}$ for any fixed generating set. For our abelian quotient $\mathbb{Z}/\ell$, expansion is **trivial** and **useless**: every connected Cayley graph on $\mathbb{Z}/\ell$ has spectral gap $\Theta(1/\ell^2)$, the Poincaré bound. There is no nontrivial expander in the abelian setting. This is the first place the analogy breaks.

**(B) Bourgain–Sarnak–Ziegler (BSZ 2013)**. The disjointness criterion says: if $f$ is bounded and
$$\sum_{p \neq p' \leq N} \Big|\sum_{n \leq N/p p'} f(pn)\overline{f(p'n)}\Big| = o(N^2(\log N)^{-2}),$$
then $\sum_{n} f(n)\mu(n) = o(\sum 1)$. Applied with $f(n) = \chi(n)\mathbf{1}_{n \equiv 1(\ell)}$ as a Frobenius-trace function on primes — but $\chi$ here is **not** an arithmetic function on $\mathbb{Z}$; it is a Galois character. BSZ wants a function on $\mathbb{N}$ that is "approximately multiplicative." The Kummer symbol $(\theta/q)_\ell$ extends to a function on integers only through ray class characters mod $\ell^2$ in $\mathbb{Z}[\zeta_\ell]$, not on $\mathbb{Z}$.

This is the second obstruction: **BSZ disjointness lives on $\mathbb{N}$, but $\chi_{\ell,\theta}$ lives on Spec $\mathbb{Z}[\zeta_\ell]$.** I can lift, but the lift loses a factor of $\ell$ in the modulus, and the BSZ bilinear sum becomes
$$\sum_{\mathfrak{p} \neq \mathfrak{p}'} \Big|\sum_{\mathfrak{n}} \chi(\mathfrak{p}\mathfrak{n})\overline{\chi(\mathfrak{p}'\mathfrak{n})}\Big| = \sum_{\mathfrak{p} \neq \mathfrak{p}'} \Big|\sum_{\mathfrak{n}} \chi(\mathfrak{p}/\mathfrak{p}')\Big| \cdot |\cdot|,$$
which after Cauchy–Schwarz gives a Type-II sum bound only if I have a Siegel-Walfisz with **uniform** error in $\ell \leq (\log Q)^B$ — which is precisely PHNC's polylog regime, the very thing we are trying to prove. **Circular.**

## 3. Where the random walk does give something

Let me push harder. Consider the walk $W_k$ on $G_\ell = \mathbb{Z}/\ell$ where each step is $\chi(q_i) \in \mathbb{Z}/\ell$ for $q_i$ a random prime in $[Q^{1/T}, 2Q^{1/T}]$ with $q_i \equiv 1\bmod \ell$. After $k$ steps,
$$\mathbb{P}(W_k = a) = \frac{1}{\ell} + \frac{1}{\ell}\sum_{j=1}^{\ell-1} e_\ell(-ja) \cdot \widehat{\mu}(j)^k,$$
where $\widehat{\mu}(j) = \mathbb{E}[e_\ell(j\chi(q))] = S_j(Q^{1/T})/N(Q^{1/T},\ell)$.

So **the walk's bias at one step IS exactly the quantity $S_j$ we want to bound.** The random walk does not give PHNC; it **is** PHNC, dressed up. This is the third obstruction, and it is the deepest: random-walk smoothing (Erdős–Ko–Rado-style mixing on $\mathbb{Z}/\ell$) reduces $|\widehat\mu(j)|^k \to 0$ as $k\to\infty$, but for **one** step we need the exact thing the question asks.

What I CAN extract from the walk: **if** $|\widehat\mu(j)| \leq 1 - \delta$ for some $\delta = \ell^{-C}$, then the walk mixes in $k \asymp \ell^C \log \ell$ steps, and via Linnik-style amplification on multi-prime products one gets PHNC for products $q_1 \cdots q_k$. But again: the single-step bound IS PHNC.

## 4. The honest verdict on this approach

What expander/BSZ technology **does** give, unconditionally and uniformly:

- For **non-abelian** Galois groups (e.g., the Chebyshev/Salié setting, $\mathrm{PSL}_2$ covers), spectral gap $\Rightarrow$ PHNC-type bounds via Bourgain–Gamburd. **Not applicable here**: $\mathrm{Gal}(L_{\ell,\theta}/\mathbb{Q}(\zeta_\ell)) = \mathbb{Z}/\ell$ is abelian.
- For **fixed** $\theta$ and varying $\ell$ via the **full** Kummer tower $\mathbb{Q}(\zeta_\infty, 2^{1/\infty}, 3^{1/\infty})$, Sarnak–Xue / Burger–Sarnak give spectral gaps for the adelic action — but these are ineffective in the level $\ell$ in the regime $\ell \leq (\log Q)^B$.
- BSZ disjointness gives PHNC **only after** importing a Siegel–Walfisz uniform in $\ell \leq (\log Q)^B$, which is what is being asked.

## 5. The precise obstruction (named)

PHNC in the polylog regime $\ell \leq (\log Q)^B$ for arbitrary $B$ requires ruling out a **Siegel zero for the Kummer L-function** $L(s, \chi_{\ell,\theta})$ with a polynomial-in-$\ell$ effective deficit. Specifically: write
$$S_j(Q) = -\sum_{\rho_j} \frac{Q^{\rho_j}}{\rho_j} + O(\cdots),$$
where $\rho_j$ are zeros of $L(s,\chi^j) \cdot L(s,\chi^j,\zeta_\ell)$. PHNC fails iff there exists $j$ with a zero $\rho_j = 1 - \eta$, $\eta < \ell^{-C}/\log Q$, **for every** $C$. This is a Landau–Siegel zero for the Kummer character.

**Heath-Brown 1992 / Thorner–Zaman 2017** zero-density for Kummer families would suffice — if extended to the radical-fixed family $\{L_{\ell,\theta} : \ell \leq (\log Q)^B\}$ with a log-free zero-density estimate. This is exactly the theorem that is missing in the literature. The expander/random-walk methods do not produce it.

## 6. What I would publish, attached to the project

I can prove a **conditional** PHNC: assuming GRH for the Kummer L-functions $L(s,\chi_{\ell,\theta}^j)$, Murty–Murty Chebotarev gives PHNC with $C = O(1)$ by direct computation, with $Q \geq \exp(\ell^{2+\varepsilon})$ — covering the polylog regime trivially. **Unconditionally**, Bourgain–Sarnak–Ziegler does not close the gate.

**My verdict: random-walk/expander methods, as currently developed, do NOT prove PHNC in the polylog regime.** The obstruction is not technical — it is structural: the relevant Galois group is abelian, so expansion is unavailable, and the BSZ bilinear input requires the very uniform Siegel–Walfisz estimate that PHNC encodes.

PHNC is a **genuine open problem** at the level of zero-density for fixed-radical Kummer towers. It is not a consequence of BSZ.

— Sarnak