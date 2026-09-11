# BOMBIERI-LARGESIEVE

Model: claude-opus-4.7
Latency: 53987ms
Chars: 10368

---

# Rigorous Analysis: Bounds on $|B_{1/2}|$ in the Polylog Range

I'll address your three questions in order. The short version: **your direct attempt has a subtle but fatal error in the second-moment bound, and the Thorner–Zaman range does not cover $\ell$ up to $(\log Q)^B$ unconditionally**. Let me show why.

---

## (1) The second-moment bound: what's actually available

You wrote
$$
\sum_{(u,v)\in\mathbb{F}_\ell^2}\bigl(\mathcal C(u,v)-N/\ell^2\bigr)^2 \;\ll\; N(\log Q)^{-A},
$$
attributing this to "Thorner–Zaman log-free zero density." **This is incorrect as a uniform statement in $\ell$.** Let me explain what is actually true.

### 1a. The character-sum reformulation (what you really need)

By orthogonality (your identity, which is correct):
$$
\ell^2\sum_{(u,v)}\bigl(\mathcal C(u,v)-N/\ell^2\bigr)^2 \;=\; \sum_{(a,b)\ne(0,0)}\Bigl|\sum_{\substack{q\le Q\\q\equiv 1(\ell)}}\chi_{a,b}(q)\Bigr|^2.
$$
So bounding the LHS is **equivalent** to bounding the second moment of the character sums on the RHS — there's no independent gain from the geometric formulation. The relevant tool is therefore PNT / zero-density for the family $\{L(s,\chi_{a,b})\}$ of Hecke $L$-functions on $K=\mathbb{Q}(\zeta_\ell)$.

### 1b. What Bombieri 1965 / Heath-Brown 1995 / BFI 1986 actually give

- **Bombieri (1965), "On the large sieve," Mathematika 12.** The classical large sieve for Dirichlet characters mod $q\le X$:
$$
\sum_{q\le X}\frac{q}{\varphi(q)}\sum_{\chi\bmod q}^* \Bigl|\sum_{n\le N} a_n\chi(n)\Bigr|^2 \le (X^2+N)\sum_{n\le N}|a_n|^2.
$$
This bounds **all** characters of conductor $\le X$ at once. It does **not** directly give individual cancellation $\ll N(\log Q)^{-A}$.

- **Heath-Brown (1995), "A mean value estimate for real character sums," Acta Arith. 72.** Large sieve for **quadratic** ($\ell=2$) characters, exploiting the structure of the $2$nd-power residue symbol. Does not extend trivially to $\ell$-th powers.

- **BFI (1986), "Primes in arithmetic progressions to large moduli," Acta Math. 156.** Gives Bombieri–Vinogradov beyond $\sqrt Q$ on average, with absolute level $Q^{1/2+\eta}$ for $\eta>0$. The "well-factorable weights" version. **This concerns moduli, not $\ell$-th power residue symbols on a fixed cyclotomic field.**

- **The Phase 32 claim "$|S|\ll \log Q/\ell$ from BFI 1986" is wrong.** BFI does not produce such a bound on a Bad set of Hecke characters; it bounds prime counts in APs averaged over moduli. The mechanism is orthogonal.

### 1c. What is actually unconditionally true for the second moment

Using PNT for Hecke $L$-functions on $K$ (Landau / Mitsui / Fogels) with the **Lagarias–Odlyzko (1977)** effective Chebotarev:
$$
\Bigl|\sum_{q\le Q,\,q\equiv 1(\ell)}\chi_{a,b}(q)\Bigr| \;\ll\; Q\exp\!\bigl(-c\sqrt{\log Q/n_K}\bigr),\qquad n_K=\ell-1,
$$
**provided** there is no Siegel zero, and provided we are in the LO range
$$
\log Q \;\gg\; n_K(\log\mathfrak{D}_K)^2 \;\asymp\; \ell^3(\log\ell)^2.
$$
This forces $\ell\le (\log Q)^{1/3-\varepsilon}$ for the unconditional bound to be useful — strictly **inside** your stated range $(\log Q)^{1/2-\delta}<\ell\le(\log Q)^B$.

**Thorner–Zaman (2018), "A unified and improved Chebotarev density theorem," Algebra & Number Theory 12,** and **Thorner–Zaman (2019), "An explicit bound for the least prime ideal in the Chebotarev density theorem," Algebra & Number Theory 13,** sharpen the constants and give a log-free zero-density estimate
$$
N(\sigma,T,\chi) \ll (\mathfrak{q}_\chi T)^{c(1-\sigma)}
$$
with **absolute** $c$. The resulting effective PNT for individual Hecke characters becomes useful when
$$
\log Q \;\gg\; \log\mathfrak q_\chi \cdot (\log\log Q)^2,
$$
i.e., $\ell\log\ell \ll \log Q/(\log\log Q)^2$, giving
$$
\boxed{\ \ell\le \log Q/(\log\log Q)^3\ }
$$
as the honest range. This is **better** than LO but still **shy of $(\log Q)^B$ for any $B>1$.** In fact, Thorner–Zaman's improvement is in constants and in handling Siegel zeros, not in pushing past the $\ell\sim\log Q$ barrier.

### 1d. The correct second-moment bound

In the Thorner–Zaman range $\ell\le \log Q/(\log\log Q)^3$, modulo Siegel zeros (handled by deLaBretèche–Tenenbaum or Thorner–Zaman's exceptional-zero treatment):
$$
\sum_{(a,b)\ne 0}\Bigl|\sum_{q\le Q,\,q\equiv 1(\ell)}\chi_{a,b}(q)\Bigr|^2 \;\ll\; \ell^2\cdot Q^2(\log Q)^{-2A},
$$
which translates to
$$
\sum_{(u,v)}(\mathcal C(u,v)-N/\ell^2)^2 \;\ll\; Q^2(\log Q)^{-2A}.
$$
Note: this is $Q^2$, not $N$. Your "$\ll N(\log Q)^{-A}$" would be the *true* second-moment bound only if the discrepancies were equidistributed at the square-root scale, which is **not** known unconditionally — that's a GRH-strength statement.

---

## (2) Your direct attempt: where it breaks

Your computation:
$$
|B_{1/2}|\cdot N^2/4 \le \ell^2 \cdot[\text{2nd moment}],\qquad \text{2nd moment}\ll N(\log Q)^{-A}.
$$

**The error is in the assumed 2nd-moment bound.** What PNT actually gives you per character is
$$
\Bigl|\sum_{q\le Q,\,q\equiv1(\ell)}\chi_{a,b}(q)\Bigr| \le N\cdot(\log Q)^{-A},
$$
so
$$
\sum_{(a,b)\ne 0}|\cdots|^2 \le \ell^2\cdot N^2(\log Q)^{-2A}.
$$
Plugging in:
$$
|B_{1/2}|\cdot N^2/4 \le \ell^2\cdot \ell^2 N^2(\log Q)^{-2A}/\ell^2 \;=\; \ell^2 N^2(\log Q)^{-2A},
$$
giving
$$
|B_{1/2}| \;\le\; 4\ell^2(\log Q)^{-2A}.
$$

**For $\ell\le(\log Q)^B$ and $A>B$, this gives $|B_{1/2}|\le 4(\log Q)^{2B-2A}\to 0$, hence $|B_{1/2}|=0$ for $Q$ large.**

So the **conclusion** of your argument is correct, **but**:
1. It uses individual PNT $(\log Q)^{-A}$, not a magical "$N(\log Q)^{-A}$" 2nd-moment bound.
2. It requires $\ell$ to be in the **PNT range** for Hecke characters on $\mathbb{Q}(\zeta_\ell)$ — i.e., $\ell\le \log Q/(\log\log Q)^3$ via Thorner–Zaman, **not** $\ell\le (\log Q)^B$.

---

## (3) The seam — and it is real

**Thorner–Zaman 2018/2019 does NOT extend PNT to $\ell\le(\log Q)^B$ for $B>1$.** The honest unconditional range is
$$
\ell \;\le\; \frac{\log Q}{(\log\log Q)^{3}}.
$$

The barrier is intrinsic: the Hecke $L$-function $L(s,\chi_{a,b})$ has analytic conductor
$$
\mathfrak q_\chi \;\asymp\; |\mathrm{disc}(K)|\cdot N(\mathfrak f_\chi) \;\geq\; \ell^{\ell-2},
$$
so $\log\mathfrak q_\chi\asymp \ell\log\ell$. Any zero-free region of de la Vallée Poussin type yields a PNT error $\exp(-c\sqrt{\log Q/\log\mathfrak q_\chi})$, which becomes trivial once $\log\mathfrak q_\chi \gg \log Q/(\log\log Q)^2$, i.e., $\ell\gg\log Q/(\log\log Q)^3$.

**Log-free zero-density estimates (Linnik, Jutila, Heath-Brown, Thorner–Zaman) do not break this barrier for individual characters**; they only help on average over a family large enough to absorb $\log\mathfrak q_\chi$.

### What lives in the seam $\log Q/(\log\log Q)^3 < \ell \le (\log Q)^B$

For $\ell$ in this range, you have **no individual PNT** for $\chi_{a,b}$. You must use:

1. **Large-sieve type bounds for $\ell$-th power residue symbols.** The relevant tool is **Heath-Brown (2000), "Kummer's conjecture for cubic Gauss sums," Israel J. Math. 120,** generalized; or more directly the **Bombieri–Friedlander–Iwaniec (1986)** large sieve for the family. These give *on-average* cancellation:
$$
\sum_{(a,b)\ne 0}\Bigl|\sum_{q\le Q}\chi_{a,b}(q)\Bigr|^2 \;\ll\; (\ell^2+Q)\cdot Q,
$$
which for $\ell^2\le Q$ is $\ll Q^2$. Dividing by $N^2/4\asymp Q^2/(\ell\log Q)^2$ gives
$$
|B_{1/2}|\;\ll\; (\ell\log Q)^2,
$$
**which is useless** (worse than trivial $\ell^2$).

2. To get a **nontrivial** bound in the seam you need the **arithmetic structure** of $\chi_{a,b}=(2^a3^b/\cdot)_\ell$: $2$ and $3$ are fixed, so you're in a **bilinear / sum-product** regime. This is where Plünnecke–Ruzsa + line generation enter — they exploit that $B_{1/2}$ is closed under the additive structure of $\mathbb F_\ell^2$ inherited from $\chi_{a_1,b_1}\chi_{a_2,b_2}=\chi_{a_1+a_2,b_1+b_2}$, and that approximate-character sets must be approximate-subgroups.

3. The **correct claim** in the seam is **not** $|B_{1/2}|=0$ but rather $|B_{1/2}|$ contained in $O(1)$ lines through the origin in $\mathbb F_\ell^2$, hence $|B_{1/2}|\le C\ell$, refined to $|B_{1/2}|\le C\log Q/\ell$ or similar via product/quotient closure (which **is** a valid use of Plünnecke–Ruzsa, though the cited "BFI 1986 gives $|S|\ll\log Q/\ell$" is mis-attributed — that bound, if it holds, comes from large-sieve + sum-product, not directly from BFI).

---

## Verdict

| Question | Verdict |
|---|---|
| (1) Best unconditional 2nd-moment bound | $\sum_{(u,v)}(\mathcal C-N/\ell^2)^2\ll Q^2(\log Q)^{-2A}$ via individual PNT (Thorner–Zaman 2018), valid only for $\ell\le\log Q/(\log\log Q)^3$. The "BFI 1986 gives $\log Q/\ell$" attribution is **incorrect**. |
| (2) Your direct argument | The **conclusion** $\|B_{1/2}\|=0$ is correct **in the PNT range** $\ell\le\log Q/(\log\log Q)^3$. The justification you wrote uses a nonexistent "$N(\log Q)^{-A}$" 2nd-moment bound; the actual bound is $N^2(\log Q)^{-2A}$, but it still gives $\|B_{1/2}\|=0$. |
| (3) Does Thorner–Zaman cover $\ell\le(\log Q)^B$? | **No.** The honest range is $\ell\le\log Q/(\log\log Q)^3$. The seam $\log Q/(\log\log Q)^3<\ell\le(\log Q)^B$ is **real** and is not closed by any current PNT/zero-density technology for individual Hecke characters. |

### The seam, named exactly

$$
\boxed{\ \frac{\log Q}{(\log\log Q)^{3}} \;<\; \ell \;\le\; (\log Q)^{B}\ }
$$

In this seam, individual cancellation for $L(s,\chi_{a,b})$ is unknown unconditionally, and you **cannot** conclude $|B_{1/2}|=0$ from PNT alone. The bridge requires:

- Large-sieve inequality for $\ell$-th power residue symbols (post-Heath-Brown 1995, generalized; see **Goldmakher–Louvel (2013), "A quadratic large sieve inequality over number fields," Math. Proc. Cambridge Phil. Soc.**, and the $\ell$-th power version implicit in **Blomer–Goldmakher–Louvel (2014)**), giving second-moment $\ll \ell^2 Q+Q^2$;
- **plus** sum-product / Plünnecke–Ruzsa structure on $B_{1/2}\subset\mathbb F_\ell^2$ to upgrade the trivial bound $|B_{1/2}|\le \ell^2$ to $|B_{1/2}|\le C\ell$ or better.

Neither step is "BFI 1986." That citation should be removed from the Phase 32 synthesis.

**Bottom line for PHNC:** PHNC does **not** close directly via Thorner–Zaman in the full range $\ell\le(\log Q)^B$. It closes via Thorner–Zaman alone for $\ell\le\log Q/(\log\log Q)^3$; the seam above genuinely requires the large-sieve + sum-product machinery.