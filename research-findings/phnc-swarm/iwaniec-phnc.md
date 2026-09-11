# IWANIEC-PHNC

Model: anthropic/claude-opus-4.7
Latency: 45715ms
Chars: 7751

---

# PHNC via Brun–Titchmarsh on $\mathbb{Q}(\zeta_\ell)$ — Iwaniec's attempt

I will be blunt. I have spent forty years sieving primes, and I will tell you exactly what the linear sieve does and does not buy you here.

## 1. The number-field Brun–Titchmarsh

Let $K$ be a number field of degree $n_K$ with discriminant $d_K$, and let $\mathfrak{m}$ be an integral ideal of norm $N\mathfrak{m}$. For a ray class $\mathfrak{a} \bmod \mathfrak{m}$,

$$
\pi_K(x; \mathfrak{m}, \mathfrak{a}) := \#\{\mathfrak{p} \subset \mathcal{O}_K : N\mathfrak{p} \le x,\ \mathfrak{p} \in \mathfrak{a}\bmod\mathfrak{m}\}.
$$

The Hinz–Lodemann theorem (Acta Arith. 1994, sharpening Schaal, J. Number Theory 1971) states:

$$
\pi_K(x;\mathfrak{m},\mathfrak{a}) \;\le\; \frac{2\,x}{h_K(\mathfrak{m})\,\log\bigl(x/(N\mathfrak{m}\cdot|d_K|^{1/n_K})^{n_K}\bigr)}
\quad\text{for } x > c\,(N\mathfrak{m})^{n_K}|d_K|.
\tag{BT-NF}
$$

Here $h_K(\mathfrak{m})$ is the ray class number, and the "2" is the linear-sieve constant — exactly Montgomery–Vaughan's $2$ for $K=\mathbb{Q}$, lifted via Rosser–Iwaniec on $\mathcal{O}_K$.

## 2. Application to $L = L_{\ell,\theta}$ over $K = \mathbb{Q}(\zeta_\ell)$

I want to upper-bound
$$
S := \#\{q\le Q\ \text{rational prime}\ :\ q\equiv 1\!\!\!\pmod\ell,\ q\ \text{splits in }L/K\}.
$$
A rational prime $q\equiv 1\pmod\ell$ splits completely in $K$ into $\ell-1$ primes $\mathfrak{q}$ of degree 1, and "$\theta$ is an $\ell$-th power mod $q$" is equivalent to each (equivalently any) such $\mathfrak{q}$ splitting completely in $L/K$. So
$$
(\ell-1)\,S \;=\; \#\{\mathfrak{q}\subset\mathcal{O}_K : N\mathfrak{q}\le Q,\ \deg\mathfrak{q}=1,\ \mathfrak{q}\ \text{splits in }L/K\}.
$$

Now $L/K$ is **abelian of degree $\ell$**, cyclic, ramified only above $\ell$ and the primes dividing $2,3$. By class field theory, splitting of $\mathfrak{q}$ in $L/K$ is governed by a ray class character of conductor $\mathfrak{f}_{L/K}$ on $K$. The conductor satisfies
$$
N_{K/\mathbb{Q}}\mathfrak{f}_{L/K} \;\le\; (6\ell)^{\,c\,\ell}
$$
because the conductor exponent at the wild prime $\mathfrak{l}\mid\ell$ is at most $\ell$ (Kummer theory of $\mathbb{Q}(\zeta_\ell,\theta^{1/\ell})/\mathbb{Q}(\zeta_\ell)$ — exponent $1+v_\mathfrak{l}(\ell)\le \ell$, and $N\mathfrak{l}=\ell$).

Splitting in $L/K$ picks out **one** ray class out of $\ell$. So apply (BT-NF) on $K=\mathbb{Q}(\zeta_\ell)$ to the modulus $\mathfrak{m}=\mathfrak{f}_{L/K}$ and a single class:

$$
(\ell-1) S \;\le\; \frac{2\,Q}{h_K(\mathfrak{m})\cdot\frac{1}{\ell-1}\log\bigl(Q/(N\mathfrak{m}\cdot|d_K|^{1/(\ell-1)})^{\ell-1}\bigr)}.
\tag{$*$}
$$

The factor $\frac{1}{\ell-1}$ inside the log is because the kernel of $\text{Cl}_K(\mathfrak{m})\to\text{Gal}(L/K)$ has index $\ell$, but I need primes lying in $\ell-1$ Frobenius classes of $K/\mathbb{Q}$ ... let me drop that and write the clean version.

## 3. The cost in the log: this is where the wheels come off

Look at the denominator. We have $n_K=\ell-1$, $|d_K|=\ell^{\ell-2}$, so $|d_K|^{1/n_K}=\ell^{(\ell-2)/(\ell-1)}\sim \ell$. And $N\mathfrak{m}\le (6\ell)^{c\ell}$. Therefore
$$
(N\mathfrak{m}\cdot|d_K|^{1/n_K})^{n_K} \;\le\; \ell^{c'\ell^2}.
$$
The Brun–Titchmarsh bound (BT-NF) is **only valid** for
$$
\log Q \;\gtrsim\; \ell^2\log\ell.
$$

In our regime $\ell\le(\log Q)^B$, we have $\log Q$ as small as $\ell^{1/B}$. **For $B<2$ the inequality is satisfied; for $B\ge 2$ it fails catastrophically** — the BT bound becomes vacuous (the log in the denominator is $\le 0$).

This is the **degree barrier** for number-field Brun–Titchmarsh, and it is the same barrier as in Lagarias–Odlyzko effective Chebotarev: the level of distribution is constrained by $\log Q \gg \log|d_L|$, and $\log|d_L|\asymp \ell^2\log\ell$.

## 4. What if we forget the degree of $K$ and sieve on $\mathbb{Z}$?

Splitting in $L/K$ pulls back to a condition on rational primes $q$. The condition "$q\equiv 1\pmod\ell$ and $\theta\in(\mathbb{F}_q^*)^\ell$" is a Chebotarev condition for $L/\mathbb{Q}$, an extension of degree $\ell(\ell-1)$, abelian over $\mathbb{Q}(\zeta_\ell)$ but **not abelian over $\mathbb{Q}$** (Galois group $\mathbb{Z}/\ell\rtimes(\mathbb{Z}/\ell)^\times$).

So I cannot detect the splitting condition by a Dirichlet character mod $q$. I can detect $q\equiv 1\pmod\ell$ that way, but not "$\theta$ is an $\ell$-th power." That latter condition is detected by a **Hecke character of $\mathbb{Q}(\zeta_\ell)$ of order $\ell$**, conductor essentially $6\ell\cdot\mathcal{O}_K$.

The linear sieve on $\mathbb{Z}$ for the AP $q\equiv 1\pmod\ell$ gives
$$
\pi(Q;\ell,1) \le \frac{2Q}{\varphi(\ell)\log(Q/\ell)} \quad(Q\ge \ell^{2+\varepsilon}),
$$
with no trouble down to $\ell\le Q^{1/2-\varepsilon}$, hence certainly for $\ell\le(\log Q)^B$. **This is the easy direction.** The hard direction is the matching upper bound that **also** imposes the $\ell$-th power condition, with a deficit factor $1-\ell^{-C}$.

## 5. The fundamental obstruction (named precisely)

The linear sieve produces upper bounds via Buchstab–Rosser weights. To beat the trivial bound $\pi(Q;\ell,1)$ by **any** factor — even $1-\ell^{-C}$ — for the sub-population $\{q : \theta\in(\mathbb{F}_q^*)^\ell\}$, the sieve must **see the Kummer character** $\chi_\theta$ of $K=\mathbb{Q}(\zeta_\ell)$.

This requires either:

**(A)** Plugging $\chi_\theta$'s $L$-function into a zero-density estimate. This is exactly Thorner–Zaman / Heath-Brown territory. The log-free density theorem of Thorner–Zaman (Duke 2018) for a fixed Hecke $L$-function $L(s,\chi_\theta)$ gives
$$
N_{\chi_\theta}(\sigma,T) \ll (D_K \cdot N\mathfrak{f}\cdot T)^{c(1-\sigma)}
$$
with $D_K=|d_K|$, and the constant $c$ **absolute**. Combined with a standard explicit-formula argument, this yields a Siegel-type zero-free region for $L(s,\chi_\theta)$ with deficit $\eta_\ell$, and
$$
\pi_{\text{split}}(Q) = \tfrac{1}{\ell}\pi(Q;\ell,1)\bigl(1+O(Q^{-\eta_\ell})\bigr) + (\text{Siegel exceptional term}).
$$
The Siegel exceptional term — and only that — prevents the conclusion. It is bounded by $Q^{1-c/\ell}\cdot\ell^{O(1)}$ unconditionally (Stark), which **is** $\le(1-\ell^{-C})\pi(Q;\ell,1)$ once $\log Q\ge \ell^{1+\delta}$, i.e., for $\ell\le(\log Q)^{1-\delta}$, i.e., **for $B<1$**.

**(B)** A genuine **uniform-in-$\ell$ Chebotarev** with polynomial deficit. This is what you have called PHNC, and it is precisely the open problem.

## 6. The honest verdict

The Brun–Titchmarsh / linear-sieve route gives:

| Range | What works | Source |
|---|---|---|
| $\ell\le(\log Q)^{1-\delta}$ | PHNC, with $C=C(\delta)$ | Lagarias–Odlyzko + Stark |
| $(\log Q)^{1-\delta}<\ell\le(\log Q)^B$, $B>1$ | **OPEN** | — |

Number-field BT (Hinz–Lodemann) **does not close the gap**, because its range of validity is $\log Q\gg \ell^2\log\ell$, which is *strictly worse* than Lagarias–Odlyzko's $\log Q\gg \ell\log\ell$ (after Stark) for our specific abelian Kummer family.

What is **missing**, named precisely, is:

> **A log-free zero-density estimate for the family $\{L(s,\chi_\theta)\}_{\ell\le(\log Q)^B}$ of Hecke $L$-functions on $\mathbb{Q}(\zeta_\ell)$, uniform in $\ell$, that beats the trivial bound by a factor $\ell^{-C}$ near $\sigma=1$, *and* a Deuring–Heilbronn repulsion handling the possible Siegel zero of $\chi_\theta$ uniformly in $\ell$.**

This is a Bombieri–Vinogradov for the Kummer tower — exactly the "KBV" you derived PHNC implies. So in the linear-sieve world, **PHNC and KBV are the same problem**, and the linear sieve sees no way to break the Siegel barrier in the polylog-$\ell$ regime.

The linear sieve does not close PHNC. It closes it for $B<1$. The barrier is Siegel, uniform over the Kummer family. That is the precise statement.

— H. Iwaniec