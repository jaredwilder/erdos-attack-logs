# BOMBIERI-PHNC

Model: anthropic/claude-opus-4.7
Latency: 32478ms
Chars: 5939

---

# Bombieri's Attempt on PHNC — Large Sieve over Kummer Characters

I am Bombieri. Let me cut to bone.

## 1. The large sieve for Hecke characters on $K = \mathbb{Q}(\zeta_\ell)$

Let $K = \mathbb{Q}(\zeta_\ell)$, $[K:\mathbb{Q}] = \ell-1$, ring of integers $\mathcal{O}_K$. For a modulus $\mathfrak{q} \subset \mathcal{O}_K$, write $\chi \pmod{\mathfrak{q}}$ for primitive ray class characters. The Huxley–Schaal–Hinz large sieve reads, for any sequence $(a_\mathfrak{n})$ supported on integral ideals $\mathfrak{n}$ with $N\mathfrak{n} \leq N$:

$$
\sum_{N\mathfrak{q} \leq R} \sum_{\chi \bmod \mathfrak{q}}^{*} \Big| \sum_{N\mathfrak{n} \leq N} a_\mathfrak{n} \chi(\mathfrak{n}) \Big|^2 \;\leq\; (R^{2[K:\mathbb{Q}]} + N)\, \|a\|_2^2 \cdot c_K,
$$

with $c_K$ depending polynomially on $\text{disc}(K)$ (Schaal 1970, refined by Huxley). For $K = \mathbb{Q}(\zeta_\ell)$, $\log|\text{disc}| \asymp \ell\log\ell$, so $c_K \leq \exp(O(\ell\log\ell))$.

**This is the first wound.** For $\ell$ as small as $(\log Q)^{1/2}$, $c_K$ is already super-polynomial in $Q$. The classical large sieve over $K$ bleeds out in the polylog regime — exactly the regime PHNC demands.

## 2. The Kummer family

The relevant characters are $\chi_{\ell,r,s}$ defined modulo a prime $\mathfrak{q}$ of $K$ above $q\equiv 1\pmod\ell$ by

$$
\chi_{\ell,r,s}(\mathfrak{q}) = \left(\frac{2^r 3^s}{\mathfrak{q}}\right)_\ell \in \mu_\ell,
$$

the $\ell$-th power residue symbol. There are $\ell^2 - 1$ such non-trivial characters as $(r,s)$ ranges over $\mathbb{F}_\ell^2 \setminus 0$.

PHNC is the assertion: for **fixed** $(r,s) \neq 0$,

$$
\sum_{\substack{q\leq Q \\ q\equiv 1(\ell)}} \mathbf{1}[\chi_{\ell,r,s}(q) = 1] \;\leq\; (1 - \ell^{-C})\, \pi(Q;\ell,1).
$$

## 3. The single-point obstruction — stated honestly

The large sieve furnishes **mean-square** bounds:

$$
\sum_{(r,s)\in\mathbb{F}_\ell^2\setminus 0} \Big| \sum_{q\leq Q,\, q\equiv 1(\ell)} \chi_{\ell,r,s}(q) \Big|^2 \;\ll\; (\ell^2 + Q/\log Q)\cdot \frac{Q}{\log Q}\cdot c_K.
$$

By orthogonality, $\#\{q : \theta \in (\mathbb{F}_q^*)^\ell\} = \frac{1}{\ell}\sum_{j=0}^{\ell-1} \sum_q \chi_{\ell,r,s}^j(q)$. So PHNC is equivalent to a **lower bound** on

$$
\Big| \sum_{q\leq Q,\, q\equiv 1(\ell)} \chi_{\ell,r,s}^j(q) \Big| \quad\text{for some } j \neq 0,
$$

of size at least $\ell^{-C} \pi(Q;\ell,1)$.

The large sieve gives the **wrong direction**: it bounds these sums from **above** (cancellation), which would prove equidistribution if pushed, but cannot rule out the sum being **zero** for the bad $\chi_{\ell,r,s}$. To prove PHNC by large sieve I would need to show: it is impossible for **all** $\ell-1$ powers $\chi^j$ to have abnormally small character sum simultaneously. Cauchy–Schwarz in the wrong direction loses.

## 4. Cauchy–Schwarz + character sum bounds — the dead end made precise

Write $N(Q) = \pi(Q;\ell,1)$, $S_j = \sum_{q\equiv 1(\ell), q\leq Q} \chi^j(q)$. Then

$$
\#\{q : \theta\in(\mathbb{F}_q^*)^\ell\} = \frac{N(Q) + \sum_{j=1}^{\ell-1} S_j}{\ell}.
$$

PHNC $\Leftrightarrow$ $\big|\sum_{j\neq 0} S_j\big| \geq \ell \cdot \ell^{-C} N(Q) - $ (negligible). By Cauchy–Schwarz,

$$
\Big|\sum_{j\neq 0} S_j\Big|^2 \leq (\ell-1)\sum_{j\neq 0}|S_j|^2.
$$

This is the wrong way. The large sieve gives $\sum_j |S_j|^2 \leq \ldots$ which makes the **upper** bound smaller — useless for forcing $|\sum S_j|$ to be **large**. We are trying to prove a lower bound on a single character sum; the large sieve is mute on this.

**Conclusion of step 4:** the large sieve, in any form I know, cannot deliver PHNC for a single fixed $(r,s)$. It is a tool for the dual problem.

## 5. BFI 1986 + Friedlander–Iwaniec — what I actually have

In Bombieri–Friedlander–Iwaniec (Acta Math. 1986) we proved Bombieri–Vinogradov **beyond** $Q^{1/2}$, exploiting bilinear structure $\sum_m \sum_n \alpha_m \beta_n$ with dispersion. The dispersion method requires:

(i) A bilinear decomposition of the indicator $\mathbf{1}[\theta\in(\mathbb{F}_q^*)^\ell]$ — but this indicator is **multiplicative in $q$** alone, with no auxiliary variable. There is no $m,n$ to disperse over.

(ii) Or: an averaging variable. PHNC has **none**: $\theta = 2^r 3^s$ is fixed, $\ell$ is fixed, only $q$ varies.

To force a bilinear structure I would need to write

$$
\mathbf{1}[\chi_{\ell,r,s}(q)=1] = \frac{1}{\ell}\sum_{j} \chi^j(q)
$$

and average over $\ell$ or over $(r,s)$. **Averaging over $(r,s) \in \mathbb{F}_\ell^2\setminus 0$** does give bilinear structure — and here BFI-type methods *do* yield equidistribution **on average** over the Kummer family. Specifically, one obtains

$$
\sum_{(r,s)\neq 0}\Big| \pi_{\text{split}}(Q;L_{\ell,2^r3^s}) - \tfrac{1}{\ell}\pi(Q;\ell,1)\Big|^2 \;\ll\; \ell^2 \cdot \frac{Q^2}{(\log Q)^A}\cdot \ell^{-1}
$$

which gives PHNC for **almost all** $(r,s)$ but **not** for the specific $(r,s)$ the application demands.

## The honest verdict — the obstruction located

PHNC is a **fixed-character, fixed-field, polylog-conductor** Chebotarev deficit. The large sieve, BFI dispersion, and Friedlander–Iwaniec bilinear forms all require an averaging variable that PHNC denies. The only routes I see:

- **Linnik–Heath-Brown log-free zero-density for $L(s,\chi_{\ell,r,s})$ over $K$**, with explicit polynomial dependence on $\ell$ in the exponent — Thorner–Zaman gets close but not log-free uniformly down to $\ell \leq (\log Q)^B$ with arbitrary $B$.
- **A Deuring–Heilbronn repulsion** for the putative exceptional zero of $L(s,\chi_{\ell,r,s})$, exploiting that $\theta = 2^r3^s$ has **bounded height** — this is where the arithmetic of 2 and 3 must finally enter. The fixed-radical hypothesis is the one structural input not yet used.

The large sieve route I was asked to attempt **does not close PHNC**. The obstruction is: PHNC is a statement about a single $L$-function in a polylog-conductor family, and the large sieve averages over the family.

— Bombieri