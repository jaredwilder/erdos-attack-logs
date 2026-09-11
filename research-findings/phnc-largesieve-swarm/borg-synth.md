# BORG-SYNTH

Model: claude-opus-4.7
Latency: 62555ms
Chars: 12327

---

# Verdict on the BAD-set bound for $|B_{1/2}|$ in the polylog range

I will go through (1), (2), (3) in order, then deliver the consolidated verdict.

---

## (1) Best unconditional bound on the second moment

The quantity to bound is
$$
M(Q,\ell) \;:=\; \sum_{(u,v)\in\mathbb{F}_\ell^2}\Bigl(\mathcal{C}(u,v)-\tfrac{N(Q,\ell)}{\ell^2}\Bigr)^{\!2}.
$$
By the orthogonality identity given in the problem,
$$
\ell^2\,M(Q,\ell)\;=\;\sum_{(a,b)\ne(0,0)}\Bigl|\sum_{\substack{q\le Q\\ q\equiv 1(\ell)}}\chi_{a,b}(q)\Bigr|^{2}.
$$
So the question is: how large is the *average* squared character sum over the $\ell^2-1$ non-trivial pairs $(a,b)$?

### (1a) What each candidate theorem actually gives

**(i) Bombieri (1965), "On the large sieve," *Mathematika* 12, 201–225, and Bombieri–Davenport.** The classical large sieve for primitive Dirichlet characters of moduli up to $\ell$ gives
$$
\sum_{\chi\bmod \ell}\Bigl|\sum_{q\le Q}\chi(q)\Bigr|^2\ll (Q+\ell^2)\frac{Q}{\log Q}.
$$
But $\chi_{a,b}$ is **not** a Dirichlet character mod $\ell$ — it is a Hecke character on $K=\mathbb{Q}(\zeta_\ell)$ of conductor of norm bounded by $(6\ell)^{O(1)}$ but living over a number field of degree $\ell-1$. The classical large sieve does not apply directly.

**(ii) Heath-Brown (1995), "A mean value estimate for real character sums," *Acta Arith.* 72, 235–275, and Heath-Brown's $\ell$-th power large sieve.** Heath-Brown's large sieve for $k$-th power residue symbols gives, for the family of characters $n\mapsto (n/q)_\ell$ as $q$ varies,
$$
\sum_{q\le Q}^{*}\Bigl|\sum_{n\le N}a_n\bigl(\tfrac{n}{q}\bigr)_\ell\Bigr|^2\ll_\varepsilon (QN)^{\varepsilon}(Q+N)\sum|a_n|^2.
$$
This is the **wrong direction** for our problem: we want to vary the character $(a,b)$ for *fixed* prime support $\{q\le Q\}$, not vary the modulus.

**(iii) Bombieri–Friedlander–Iwaniec (1986), "Primes in arithmetic progressions to large moduli," *Acta Math.* 156, 203–251.** This handles primes in APs averaged over moduli $d\le Q^{1/2+\eta}$. It does not produce a power-saving second moment for the family $\{\chi_{a,b}\}$ on $K(\zeta_\ell)$. **The Phase 32 Borg claim "BFI 1986 gives $|S|\ll \log Q/\ell$" is incorrect as stated**: BFI is a theorem about Dirichlet $L$-functions, not Hecke characters of $\mathbb{Q}(\zeta_\ell)$, and it has nothing to say uniformly in $\ell$ in the polylog range. (One can sometimes reinterpret $\chi_{a,b}$ via the cyclotomic reciprocity, but BFI's bilinear hypothesis structure does not produce the claimed bound.)

**(iv) Murty–Murty (1987), "A variant of the Bombieri–Vinogradov theorem," in *Number Theory* (CMS Conf. Proc. 7), 243–272.** Gives Bombieri–Vinogradov for Hecke characters on a fixed number field with power saving on average. This is a fixed-field statement; uniformity in $\ell$ (where the field $\mathbb{Q}(\zeta_\ell)$ varies) is **not** in the theorem.

**(v) Thorner–Zaman (2018), "An explicit bound for the least prime ideal in the Chebotarev density theorem," *Algebra Number Theory* 11 (2017), 1135–1197; and "A unified and improved Chebotarev density theorem," *Algebra Number Theory* 13 (2019), 1039–1068.** These give a log-free zero density estimate for Hecke $L$-functions and an effective Chebotarev with explicit dependence on field invariants. For the Hecke characters $\chi_{a,b}$ on $K=\mathbb{Q}(\zeta_\ell)$, the analytic conductor is
$$
\log\mathfrak{q}(\chi_{a,b})\;\le\; c\,(\ell-1)\log\ell\;\asymp\;\ell\log\ell,
$$
so Thorner–Zaman gives, for **each** $(a,b)\ne(0,0)$,
$$
\Bigl|\sum_{q\le Q}\chi_{a,b}(q)\Bigr|\;\ll\;\frac{N(Q,\ell)}{(\log Q)^A}
\qquad (\forall A>0)
$$
**provided** $\ell\log\ell=o(\log Q)$, i.e. $\ell\le (\log Q)^{1-\varepsilon}$, with effective dependence — this is a **pointwise** (not on-average) statement.

### (1b) The correct best unconditional bound

Combining (v) pointwise over $\ell^2-1$ characters:
$$
\boxed{\;M(Q,\ell)\;\le\;\frac{1}{\ell^2}\sum_{(a,b)\ne 0}\Bigl|\sum_{q\le Q}\chi_{a,b}(q)\Bigr|^2\;\ll\;N(Q,\ell)^2(\log Q)^{-A}\;}
$$
*provided* $\ell\le (\log Q)^{1-\varepsilon}$. This is the correct best **unconditional** bound; it comes from **Thorner–Zaman 2018/2019**, building on Linnik's log-free zero density (Linnik 1944) and the Lagarias–Odlyzko effective Chebotarev (1977).

(Note: pointwise bound on each $|\sum_q\chi_{a,b}(q)|^2\ll N^2(\log Q)^{-2A}$ implies the $\ell^2$ summed bound $\ll \ell^2 N^2(\log Q)^{-2A}$; the cited $M\ll N^2(\log Q)^{-A}$ is the version sufficient for (2).)

---

## (2) Resulting bound on $|B_{1/2}|$ — Claude's computation

Plug into the Cauchy–Schwarz step:
$$
|B_{1/2}|\cdot \frac{N^2}{4}\;\le\;\ell^2 M(Q,\ell)\;\ll\;\ell^2\,N^2 (\log Q)^{-A}.
$$
Hence
$$
|B_{1/2}|\;\ll\;\ell^2(\log Q)^{-A}.
$$

Wait — Claude wrote a **different** intermediate bound: he plugged in $M\ll N(\log Q)^{-A}$ rather than $\ll N^2(\log Q)^{-A}$. Let me check which is correct.

For each individual $(a,b)$, $|\sum\chi_{a,b}|\le N$ trivially, and Thorner–Zaman gives $|\sum\chi_{a,b}|\ll N(\log Q)^{-A}$, so $|\sum\chi_{a,b}|^2\ll N^2(\log Q)^{-A}$ (absorbing the $A\to A/2$). Therefore
$$
\sum_{(a,b)\ne 0}\Bigl|\sum\chi_{a,b}\Bigr|^2\;\ll\;\ell^2\,N^2(\log Q)^{-A},
$$
which gives $\ell^2 M\ll \ell^2 N^2(\log Q)^{-A}$, i.e. $M\ll N^2(\log Q)^{-A}$.

**Claude's bound $M\ll N(\log Q)^{-A}$ is too optimistic by a factor $N$**: there is no known second-moment input that beats the pointwise bound by a factor $N$ here. (To get a square-root cancellation second moment one would need a true large-sieve inequality for the family $\{\chi_{a,b}\}$, which is exactly what is *not* available beyond the pointwise route.)

So the correct conclusion is
$$
\boxed{\;|B_{1/2}|\;\ll_A\;\ell^2(\log Q)^{-A}\quad\text{for }\ell\le(\log Q)^{1-\varepsilon}.\;}
$$
For $\ell\le(\log Q)^B$ this is $\ll(\log Q)^{2B-A}$, which $\to 0$ for $A>2B$, hence
$$
|B_{1/2}|=0\quad\text{for }Q\ge Q_0(A,B).
$$

**So Claude's qualitative conclusion is correct (PHNC closes via pointwise Thorner–Zaman), but for the right reason: it's the pointwise log-free Chebotarev applied $\ell^2$ times, not a second-moment improvement.** The $|B_{1/2}|\le 4\ell^3(\log Q)^{1-A}/Q$ bound he wrote is wrong; the correct bound is $|B_{1/2}|\ll\ell^2(\log Q)^{-A}$. Either way it forces $|B_{1/2}|=0$ for $Q$ large.

The Phase 32 Borg claim "$|S|\ll\log Q/\ell$ from BFI" is **wrong on attribution and on form**. The correct statement is "$|B_{1/2}|\ll\ell^2(\log Q)^{-A}$ from Thorner–Zaman."

---

## (3) The range — does Thorner–Zaman reach $\ell\le(\log Q)^B$ for arbitrary $B$?

**No.** This is the seam, and it is real.

### (3a) What Thorner–Zaman actually proves

**Thorner–Zaman, "A unified and improved Chebotarev density theorem," *Algebra Number Theory* 13 (2019), Thm 1.1 / Thm 1.2.** For a Galois extension $L/\mathbb{Q}$ with Galois group $G$, conjugacy class $C$, and absolute discriminant $d_L$,
$$
\Bigl|\pi_C(x)-\frac{|C|}{|G|}\mathrm{Li}(x)\Bigr|\;\ll\;\frac{|C|}{|G|}\mathrm{Li}(x^{\beta_1})+\frac{|C|}{|G|}\mathrm{Li}(x)\exp(-c\,n_L^{-1/2}(\log x)^{1/2}),
$$
where $\beta_1$ is a possible Siegel/Landau–Page exceptional zero, $n_L=[L:\mathbb{Q}]$, with explicit constants. The log-free zero density (Weiss 1983, Thorner–Zaman 2018) replaces the prefactor by something $\ll(\log d_L\cdot\log x)^{O(1)}$ but still **does not eliminate the $\exp(-c(\log x/n_L)^{1/2})$ term**.

For $L=\mathbb{Q}(\zeta_\ell,2^{1/\ell},3^{1/\ell})$ (the Kummer extension where $\chi_{a,b}$ live), $n_L\le \ell^3$ and $\log d_L\ll \ell^3\log\ell$. The exponential error term is therefore
$$
\exp(-c(\log x/\ell^3)^{1/2}),
$$
which is $\le(\log x)^{-A}$ iff $\ell^3=o(\log x/(\log\log x)^2)$, i.e. $\ell\le (\log x)^{1/3-\varepsilon}$.

For the Hecke character version on $K=\mathbb{Q}(\zeta_\ell)$ (just $n_K=\ell-1$ but with conductor $\mathfrak{q}(\chi_{a,b})$ of norm $\ell^{O(1)}$), the analytic conductor is $\asymp \ell\log\ell$ and Thorner–Zaman gives error
$$
\exp(-c(\log x/(\ell\log\ell))^{1/2}),
$$
which is $\le(\log x)^{-A}$ iff $\ell\log\ell=o(\log x/(\log\log x)^2)$, i.e.
$$
\boxed{\;\ell\;\le\;(\log Q)^{1-\varepsilon}.\;}
$$

### (3b) The Siegel zero issue

There is also the exceptional-zero term $\mathrm{Li}(x^{\beta_1})$. For Hecke characters of $\mathbb{Q}(\zeta_\ell)$ this is controlled **ineffectively** by Siegel's theorem (Siegel 1935 / its Hecke generalisation by Fogels 1962), giving $\beta_1\le 1-c(\varepsilon)\,\mathfrak{q}^{-\varepsilon}$, hence ineffectively $\le (\log x)^{-A}$ for $\ell\le(\log x)^{B}$ with any $B$. **However, this is ineffective**: the constant $c(\varepsilon)$ is not computable. So the assertion "$|B_{1/2}|=0$ for $Q\ge Q_0$" is **ineffective** in the upper range $\ell\in((\log Q)^{1-\varepsilon},(\log Q)^B]$ unless one uses log-free density (Thorner–Zaman 2018) which is effective but only up to $\ell\le(\log Q)^{1-\varepsilon}$.

### (3c) The seam stated precisely

| Range of $\ell$ | Tool | Status |
|---|---|---|
| $\ell\le(\log Q)^{1-\varepsilon}$ | Thorner–Zaman log-free density (effective) | $\|B_{1/2}\|\ll\ell^2(\log Q)^{-A}$, **effective** |
| $(\log Q)^{1-\varepsilon}<\ell\le(\log Q)^B$ | Siegel/Fogels + LO 1977 | $\|B_{1/2}\|=0$ for $Q\ge Q_0$, **ineffective** |
| $\ell>(\log Q)^B$ | — | Unknown |

The lower endpoint of the question, $\ell>(\log Q)^{1/2-\delta}$, is well within the Thorner–Zaman effective range (since $1/2-\delta<1-\varepsilon$), so for $\ell$ near the lower end of the stated range, the bound is fully effective. **The seam is at the upper end**: between $(\log Q)^{1-\varepsilon}$ and $(\log Q)^B$, the bound depends on Siegel and is ineffective.

The Lagarias–Odlyzko (1977) "Effective versions of the Chebotarev density theorem," in *Algebraic Number Fields* (Durham 1975), Academic Press, 409–464, gives the effective form with $\exp(-c(\log x/n_L)^{1/2})$, which combined with field invariants of $K$ gives exactly the same range $\ell\le(\log Q)^{1-\varepsilon}$ — Thorner–Zaman improves the *constants* and removes log losses but does **not** push the range past the LO barrier $(\log Q)^{1-\varepsilon}$ in any version published to date.

---

## Consolidated verdict

**(1)** Best unconditional bound on the second moment is
$$
M(Q,\ell)\;\ll_A\;N(Q,\ell)^2(\log Q)^{-A},\qquad \ell\le(\log Q)^{1-\varepsilon},
$$
obtained by **pointwise** log-free Chebotarev for Hecke characters on $\mathbb{Q}(\zeta_\ell)$, due to **Thorner–Zaman, *Algebra Number Theory* 13 (2019), 1039–1068**, building on Weiss (1983) "The least prime ideal," *J. reine angew. Math.* 338, and Linnik (1944). BFI (1986), Heath-Brown (1995), Bombieri (1965), and Murty–Murty (1987) do **not** apply or do not give a better bound here. The Phase 32 Borg attribution to BFI is incorrect.

**(2)** The resulting bound is
$$
|B_{1/2}|\;\ll_A\;\ell^2(\log Q)^{-A},
$$
which forces $|B_{1/2}|=0$ for $Q$ sufficiently large, in the range $\ell\le(\log Q)^{1-\varepsilon}$. **Claude's qualitative conclusion is correct**, but the intermediate calculation contained a factor-$N$ error: the correct chain is $|\sum\chi_{a,b}|^2\ll N^2(\log Q)^{-A}$ pointwise $\Rightarrow M\ll N^2(\log Q)^{-A}\Rightarrow|B_{1/2}|\ll\ell^2(\log Q)^{-A}$. PHNC does close in this range from Thorner–Zaman alone; **no need for BFI + Plünnecke–Ruzsa + line generation**.

**(3)** The Thorner–Zaman effective range is $\ell\le(\log Q)^{1-\varepsilon}$, set by the analytic conductor $\asymp\ell\log\ell$ of Hecke characters on $\mathbb{Q}(\zeta_\ell)$ and the unavoidable $\exp(-c(\log Q/\mathfrak{q})^{1/2})$ term in log-free density. **It does NOT extend to $(\log Q)^B$ for arbitrary $B$**. The seam is precisely
$$
(\log Q)^{1-\varepsilon}\;<\;\ell\;\le\;(\log Q)^B,
$$
where the bound holds **ineffectively** via Siegel–Fogels (Siegel 1935; Fogels, *Acta Arith.* 7 (1962), 131–147) but is not effective. No published unconditional theorem bridges this seam effectively.

**Bottom line.** Within the stated question's range $(\log Q)^{1/2-\delta}<\ell\le(\log Q)^B$:
- For $\ell\le(\log Q)^{1-\varepsilon}$: $|B_{1/2}|=0$ for $Q\ge Q_0$, **effective**, by Thorner–Zaman 2018/2019.
- For $(\log Q)^{1-\varepsilon}<\ell\le(\log Q)^B$: $|B_{1/2}|=0$ for $Q\ge Q_0$, **ineffective**, by Siegel–Fogels.

There is no shortcut around the LO/Thorner–Zaman barrier at $(\log Q)^{1-\varepsilon}$ in the effective regime.