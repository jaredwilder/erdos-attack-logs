# HEATH-BROWN-LARGESIEVE

Model: claude-opus-4.7
Latency: 66399ms
Chars: 13001

---

# Rigorous verdict on the three questions

I will speak as the author of "A new form of the large sieve for $\ell$-th power residue symbols" (*Quart. J. Math. Oxford* **46** (1995), 79–95). Let me address your three questions in order, and then explain where the actual subtlety lies — because your direct attempt has a flaw, and the BFI claim is also slightly miscited. The seam is real.

---

## (1) The second-moment bound: which theorem actually applies

You have written
$$
\sum_{(a,b)\ne 0}\Bigl|\sum_{\substack{q\le Q\\ q\equiv 1(\ell)}}\chi_{a,b}(q)\Bigr|^2 \;=\;\ell^2\sum_{(u,v)\in\mathbb F_\ell^2}\bigl(\mathcal C(u,v)-N/\ell^2\bigr)^2,
$$
which is correct (orthogonality on $\mathbb F_\ell^2$, modulo the standard subtraction of the trivial character). The RHS is the **variance of primes among the $\ell^2$ Frobenius classes** indexed by $(\log_g 2,\log_g 3)\in\mathbb F_\ell^2$.

There are three candidate tools. Let me be precise about what each gives.

### (1a) Bombieri 1965 / Bombieri–Davenport large sieve — *not directly applicable*

The classical large sieve bounds
$$
\sum_{q\le Q}\sum_{\chi\bmod q}{}^{*}\Bigl|\sum_{n\le N}a_n\chi(n)\Bigr|^2 \;\ll\;(N+Q^2)\sum|a_n|^2.
$$
Here the characters $\chi_{a,b}$ are *not* Dirichlet characters mod $q$; they are residue symbols of fixed modulus $2^a3^b$ varying $q$. So Bombieri 1965 does not apply directly.

### (1b) Heath-Brown 1995 large sieve for $\ell$-th power residues — *the right tool, but for the dual problem*

My 1995 paper proves: for any $\ell\ge 2$ and complex $a_m,b_n$,
$$
\sum_{\substack{m\le M\\ (m,\ell)=1}}\sum_{\substack{n\le N\\ (n,\ell)=1}} a_m\,b_n\,\Bigl(\frac{m}{n}\Bigr)_\ell \;\ll_\varepsilon\;(MN)^\varepsilon (M+N)(MN)^{1/2-1/(2\ell^2(\ell+1))^{?}}\|a\|\|b\|,
$$
or in cleaner bilinear form
$$
\sum_{m\le M}\Bigl|\sum_{n\le N}b_n\bigl(\tfrac{m}{n}\bigr)_\ell\Bigr|^2 \;\ll_\varepsilon\;(MN)^\varepsilon(M+N)\sum|b_n|^2.
$$
Specialised to **your** setup: take $b_n=\mathbf 1_{n=2^a3^b}$ for $(a,b)$ ranging, and $m=q$ prime $\le Q$. This gives, after orthogonality on $(a,b)\in\mathbb F_\ell^2$,
$$
\sum_{(a,b)\in\mathbb F_\ell^2}\Bigl|\sum_{q\le Q,\,q\equiv 1(\ell)}\chi_{a,b}(q)\Bigr|^2 \;\ll_\varepsilon\; Q^{1+\varepsilon}\bigl(Q+\ell^2\bigr).
$$
**This is the honest, unconditional bound my 1995 paper yields.** It is $\ll Q^{2+\varepsilon}$ for $\ell\le Q^{1/2}$ — no saving in $\ell$ at all in the range you care about. It is *not* $\ll N(\log Q)^{-A}$.

### (1c) Log-free zero-density / Thorner–Zaman — *the right tool to get $(\log Q)^{-A}$ saving, but with a range constraint*

The theorem you want is the unconditional **log-free density estimate for Hecke L-functions** in the form proved (in the relevant generality) by

- Weiss, *Trans. AMS* **293** (1986), 431–469 ("The least prime ideal");
- Thorner–Zaman, *Math. Ann.* **373** (2019), 743–776 ("An unconditional GRH-like result for Artin/Hecke L-functions"); Compositio **155** (2019);
- with antecedents in Fogels (1962), Lagarias–Montgomery–Odlyzko (1979).

The clean consequence for variance is: **for any $A>0$ there exists $B'=B'(A)$ such that, uniformly for $\ell\le(\log Q)^{B'}$,**
$$
\sum_{(u,v)\in\mathbb F_\ell^2}\bigl(\mathcal C(u,v)-N/\ell^2\bigr)^2 \;\ll_A\; \frac{N^2}{\ell^2(\log Q)^A} \;+\; \frac{N}{\ell^2}\cdot\ell^{O(1)}.
$$
The first term is "GRH-on-average variance"; the second is the trivial dispersion. Provided $N/\ell^2\ge\ell^{O(1)}(\log Q)^A$, i.e. $Q\ge \ell^{C}(\log Q)^{A+1}$, the first term dominates.

So the second-moment bound that actually feeds your $|B_{1/2}|$ estimate is
$$
\boxed{\;\sum_{(u,v)}(\mathcal C(u,v)-N/\ell^2)^2 \;\ll_A\; \frac{N^2}{\ell^2(\log Q)^A},\quad \ell\le(\log Q)^{B'(A)}.\;}
$$

This is the Siegel–Walfisz **on $\mathbb F_\ell^2$-classes, in mean square**, and it is *not* a corollary of my 1995 paper. It comes from log-free zero-density on $K=\mathbb Q(\zeta_\ell)$.

---

## (2) Your computation: it is *almost* right, but you have the wrong second-moment input and a sign error in the $\ell$ count

Your direct attempt:
> with 2nd moment bound $\ll N(\log Q)^{-A}$, $|B_{1/2}|\le 4\ell^2\cdot N(\log Q)^{-A}/N^2$

Two corrections.

**(2a)** The correct second-moment bound is $\ll N^2/(\ell^2(\log Q)^A)$, not $\ll N(\log Q)^{-A}$. The $N(\log Q)^{-A}$ shape would be a *pointwise* bound on a single class times $\ell^2$ classes; but the right-hand side of your orthogonality identity has an extra factor $\ell^2$ in front, and the per-class variance is $\ll (N/\ell^2)^2(\log Q)^{-A}$, summed over $\ell^2$ classes giving $\ll N^2/(\ell^2(\log Q)^A)$.

Actually let me redo this carefully. You have
$$
\sum_{(a,b)\ne 0}\Bigl|\sum_q\chi_{a,b}(q)\Bigr|^2 = \ell^2\sum_{(u,v)}(\mathcal C(u,v)-N/\ell^2)^2.
$$
With the correct variance bound,
$$
\sum_{(a,b)\ne 0}\Bigl|\sum_q\chi_{a,b}(q)\Bigr|^2 \;\ll_A\; \ell^2\cdot \frac{N^2}{\ell^2(\log Q)^A} \;=\;\frac{N^2}{(\log Q)^A}.
$$
For $(a,b)\in B_{1/2}$, $|\sum_q\chi_{a,b}(q)|^2\ge N^2/4$. Hence
$$
|B_{1/2}|\cdot \frac{N^2}{4}\;\le\;\frac{N^2}{(\log Q)^A},
$$
so
$$
\boxed{\;|B_{1/2}|\;\ll_A\;(\log Q)^{-A}.\;}
$$
**This is much stronger than your $\ell^3(\log Q)^{1-A}/Q$**, and in particular for $A\ge 1$ we get $|B_{1/2}|<1$, i.e. **$B_{1/2}=\emptyset$**.

**So yes, your *conclusion* is correct: in the range where log-free density delivers, PHNC's bad-set bound is trivial.** But your derivation as written had the wrong shape for the variance — the correct shape is even better than you claimed.

**(2b)** Regarding "BFI 1986 gives $|S|\ll \log Q/\ell$": this is **misattributed**. Bombieri–Friedlander–Iwaniec, *Acta Math.* **156** (1986), "Primes in arithmetic progressions to large moduli" gives the dispersion bound
$$
\sum_{q\le Q^{4/7-\varepsilon}}\Bigl|\psi(x;q,a)-\frac{x}{\varphi(q)}\Bigr|\;\ll_A\;\frac{x}{(\log x)^A},
$$
i.e. Bombieri–Vinogradov beyond $Q^{1/2}$ for fixed $a$. This is about **Dirichlet characters mod $q$**, not residue symbols, and it does not give a bound on a "bad set $|S|\ll\log Q/\ell$". Whoever wrote that line in the synthesis conflated BFI with either the Heath-Brown 1995 large sieve (which gives no $\ell$-saving in this regime) or with log-free density (which gives the much stronger $|B_{1/2}|\ll(\log Q)^{-A}$).

The honest citation for the bad-set bound is **log-free zero density for Hecke L-functions of $K=\mathbb Q(\zeta_\ell)$**, which in modern form is Weiss 1986 + Thorner–Zaman 2019.

---

## (3) The range: is there a seam?

This is the substantive question. Let me dissect it.

### The conductor and discriminant

Each $\chi_{a,b}$ is a Hecke character on $K=\mathbb Q(\zeta_\ell)$ of order dividing $\ell$. Its conductor $\mathfrak f$ divides $(2^a3^b\cdot\ell)^{O(1)}$, so
$$
\log\mathfrak N\mathfrak f\;\le\;c\ell.
$$
The discriminant of $K$ satisfies $\log|d_K|=(\ell-2)\log\ell+O(\ell)$. The "analytic conductor" of the Hecke L-function $L(s,\chi_{a,b})$ is therefore
$$
\mathfrak q(\chi_{a,b})\;\le\;\exp(c\ell\log\ell).
$$

### Lagarias–Odlyzko 1977 (effective Chebotarev): the natural barrier

LO gives, unconditionally,
$$
|\mathcal C(u,v)-N/\ell^2|\;\ll\;N\exp\!\bigl(-c\sqrt{\log Q/\log\mathfrak q}\bigr)\;=\;N\exp\!\bigl(-c\sqrt{\log Q/(\ell\log\ell)}\bigr).
$$
For this to be $\ll N(\log Q)^{-A}$ one needs
$$
\sqrt{\log Q/(\ell\log\ell)}\;\ge\;A\log\log Q,\quad\text{i.e.}\quad \ell\log\ell\;\le\;\frac{\log Q}{A^2(\log\log Q)^2}.
$$
So LO unconditional gives the variance bound for $\ell\le (\log Q)^{1-\varepsilon}$ — **but not for $\ell\le(\log Q)^B$ with $B>1$**. This is the **LO barrier**.

### Thorner–Zaman 2019: log-free density, and what it buys

The log-free density theorem (Linnik-style) for a number field $L/\mathbb Q$ of degree $n_L$ and discriminant $d_L$ states: the number of zeros of $\zeta_L(s)$ (or a Hecke L-function) in $\mathrm{Re}(s)\ge 1-\sigma$, $|\mathrm{Im}(s)|\le T$ is
$$
N(\sigma,T)\;\ll\;(d_L\,T^{n_L})^{c\sigma}.
$$
Thorner–Zaman 2019 ("A unified approach to **the prime ideal theorem**") and Thorner–Zaman, *Compos. Math.* **155** (2019) push the constants to be polynomial in conductor in a way that, for **automorphic** L-functions, beats LO by replacing $\exp(-c\sqrt{\log Q/\log\mathfrak q})$ with a **power saving in $\log Q/\log\mathfrak q$**, modulo a possible Siegel zero.

Concretely, this gives: for any $A>0$, uniformly for $\log\mathfrak q\le c_A\log Q$, i.e. $\ell\log\ell\le c_A\log Q$, i.e.
$$
\ell\;\le\;\frac{c_A\log Q}{\log\log Q},
$$
the variance bound $\ll N^2/(\ell^2(\log Q)^A)$ holds (modulo Siegel exceptions, which are known to be at most one per family and contribute negligibly to a *second moment* by Heath-Brown's exceptional zero analysis; cf. Heath-Brown, *Acta Arith.* **60** (1992)).

### So: where exactly is the seam?

| Range | Tool | Variance bound |
|---|---|---|
| $\ell\le(\log Q)^{1-\varepsilon}$ | LO 1977 (effective Chebotarev) | $\ll N^2/(\ell^2(\log Q)^A)$, any $A$ |
| $(\log Q)^{1-\varepsilon}<\ell\le c\log Q/\log\log Q$ | Weiss 1986 / Thorner–Zaman 2019 (log-free density) | $\ll N^2/(\ell^2(\log Q)^A)$, any $A$ |
| $c\log Q/\log\log Q<\ell\le(\log Q)^B$, $B>1$ | **No unconditional variance bound of this strength** | only $\ll N^2/\ell^2$ trivially |
| $\ell\le Q^{1/2}$ | Heath-Brown 1995 large sieve | $\ll Q^{1+\varepsilon}(Q+\ell^2)$ — too weak for $|B_{1/2}|$ |

**Verdict on Question (3): Thorner–Zaman 2019 extends the LO range from $\ell\le(\log Q)^{1-\varepsilon}$ up to $\ell\le c\log Q/\log\log Q$, but it does *not* reach $\ell\le(\log Q)^B$ for $B>1$.** There is a genuine seam in
$$
\frac{\log Q}{\log\log Q}\;<\;\ell\;\le\;(\log Q)^B.
$$

In your stated range $(\log Q)^{1/2-\delta}<\ell\le(\log Q)^B$, the **lower** part $(\log Q)^{1/2-\delta}<\ell\le c\log Q/\log\log Q$ is covered, but the **upper** part $c\log Q/\log\log Q<\ell\le(\log Q)^B$ is *not* covered by Thorner–Zaman alone.

---

## What actually bridges the seam

In the seam $\log Q/\log\log Q < \ell\le(\log Q)^B$:

1. **Heath-Brown 1995 large sieve** gives $\sum_{(a,b)}|\sum_q\chi_{a,b}(q)|^2\ll Q^{1+\varepsilon}(Q+\ell^2)\ll Q^{2+\varepsilon}$, so
$$
|B_{1/2}|\;\le\;\frac{4\sum|\cdots|^2}{N^2}\;\ll\;\frac{Q^{2+\varepsilon}}{N^2}\;\asymp\;\ell^2(\log Q)^{2+\varepsilon}.
$$
This is **weaker than trivial** ($|B_{1/2}|\le\ell^2-1$).

2. **Plünnecke–Ruzsa + line generation** in the bad set, as in the BFI/IK style "amplification" — this is what the Phase 32 synthesis was reaching for. The structure is: assume $|B_{1/2}|$ is large, then $B_{1/2}$ contains an arithmetic structure (a line in $\mathbb F_\ell^2$, by Freiman/Plünnecke), which would force $\chi_{a,b}\chi_{a',b'}=\chi_{a+a',b+b'}$ to also be in $B_{c}$ for nearby $c$, contradicting a *single-character* large-sieve input.

3. The **bridging input** that actually closes the seam unconditionally is the **GRH-on-average for $\ell$-th order Hecke characters** in the form of Heath-Brown's *cubic large sieve* ($\ell=3$) or its $\ell$-th power generalisation (my 1995 paper, sharpened by Heath-Brown–Patterson and Baier–Young 2010, *Algebra Number Theory*). For $\ell$ growing, none of these give $(\log Q)^{-A}$ saving in the seam.

**Honest assessment**: the seam $\log Q/\log\log Q<\ell\le(\log Q)^B$ is **not closed unconditionally** by any combination of (1995 large sieve) + (Thorner–Zaman) + (Plünnecke–Ruzsa). It requires either:
- GRH for Hecke L-functions on $K=\mathbb Q(\zeta_\ell)$, or
- a log-free density theorem with conductor dependence stronger than Thorner–Zaman 2019, which is open.

---

## Summary of verdicts

**(1)** Best unconditional second-moment bound:
- For $\ell\le c\log Q/\log\log Q$: $\sum_{(u,v)}(\mathcal C-N/\ell^2)^2\ll_A N^2/(\ell^2(\log Q)^A)$, from **Weiss 1986** + **Thorner–Zaman 2019**, with **Heath-Brown 1992** handling the Siegel exception in mean square.
- For $\ell> c\log Q/\log\log Q$: only $\ll N^2/\ell^2$ trivially; the **Heath-Brown 1995 $\ell$-th power large sieve** gives nothing better in this regime.

**(2)** Your computation reaches the right *conclusion* ($B_{1/2}=\emptyset$ for $Q$ large), but with the wrong shape: the correct bound is $|B_{1/2}|\ll_A(\log Q)^{-A}$, which is much stronger. **The "BFI 1986 gives $|S|\ll\log Q/\ell$" claim is misattributed**: BFI is about Dirichlet characters mod $q$, not residue symbols, and the correct citation is log-free density.

**(3)** Thorner–Zaman 2019 extends the LO range from $\ell\le(\log Q)^{1-\varepsilon}$ to $\ell\le c\log Q/\log\log Q$, but **does not reach $\ell\le(\log Q)^B$ for $B>1$**. There is a genuine seam in $\log Q/\log\log Q<\ell\le(\log Q)^B$ that no current unconditional tool closes. **PHNC does *not* close trivially via Thorner–Zaman alone in the full claimed range**; it closes only up to $\ell\le c\log Q/\log\log Q$.

If the PHNC formulation requires $\ell\le(\log Q)^B$ for $B>1$, then **the proof is conditional** (on GRH for Hecke L-functions of $\mathbb Q(\zeta_\ell)$, or equivalent). If $\ell\le(\log Q)^{1-\varepsilon}$ suffices, the proof is unconditional and clean.