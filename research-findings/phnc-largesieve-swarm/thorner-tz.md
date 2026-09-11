# THORNER-TZ

Model: claude-opus-4.7
Latency: 51459ms
Chars: 9305

---

# Rigorous verdict on Questions (1)–(3)

I'll be direct, since you've asked for it. The short answer is: **your direct attempt in (2) is essentially correct in the range where the log-free zero density estimate is genuinely log-free in $\ell$, and that range is exactly the seam you're worried about.** Let me state precisely what my paper with Zaman gives, and what it does not.

---

## (1) The 2nd moment of prime discrepancy

The object
$$
M(Q,\ell) \;:=\; \sum_{(u,v)\in\mathbb F_\ell^2}\Bigl(\mathcal C(u,v)-\tfrac{N(Q,\ell)}{\ell^2}\Bigr)^2
$$
counts Frobenius-discrepancy in the biquadratic Kummer extension
$$
L_{a,b} \;=\; \mathbb Q(\zeta_\ell,\,2^{1/\ell},\,3^{1/\ell}),\qquad [L_{a,b}:\mathbb Q]=\ell^2(\ell-1).
$$
By orthogonality (your identity),
$$
M(Q,\ell) \;=\; \ell^{-2}\sum_{(a,b)\ne(0,0)}\Bigl|\sum_{\substack{q\le Q\\ q\equiv 1(\ell)}}\chi_{a,b}(q)\Bigr|^{2}.
$$
Each $\chi_{a,b}$ is a non-trivial ray class character of $K=\mathbb Q(\zeta_\ell)$ of conductor dividing $(6\ell)\cdot\mathcal O_K$, so $\log\mathfrak f(\chi_{a,b})\ll \ell\log\ell$. The relevant inputs are:

(a) **Heath-Brown (1995), "A mean value estimate for real character sums," Acta Arith. 72**, and its $\ell$-th power generalization in Heath-Brown's large sieve setup — this gives a large-sieve bound for $\ell$-th power residue symbols, but with a constant that grows like $\ell^{O(1)}$ and is not log-free in the conductor of the character. It is sharp on average over $(a,b)$ but loses to LO once $\ell$ exceeds $(\log Q)^{1-\varepsilon}$.

(b) **Thorner–Zaman (2018), "A unified and improved Chebotarev density theorem," Algebra & Number Theory 13 (2019), no. 5, 1039–1068**, builds on **Kowalski–Michel (2002), "A lower bound for the rank of $J_0(q)$"** and **Weiss (1983), "The least prime ideal," J. reine angew. Math. 338** and gives, for any Galois $L/\mathbb Q$ with group $G$ and any conjugacy-stable $C\subset G$:
$$
\Bigl|\pi_C(Q,L/\mathbb Q)-\frac{|C|}{|G|}\,\mathrm{Li}(Q)\Bigr|
\;\ll\; \frac{|C|}{|G|}\,\mathrm{Li}(Q^{\beta_0}) + |C|\,Q\exp\!\Bigl(-c\,\frac{\log Q}{\sqrt{\log Q}+\log D_L}\Bigr),
$$
**provided** $\log Q \ge c'(\log D_L)(\log\log D_L)^2$ — this is the *log-free* form, where $\beta_0$ is the (possibly non-existent) exceptional Landau–Siegel zero of $\zeta_K$.

The crucial output for our 2nd moment, applied to each $L_{a,b}/\mathbb Q$ with $\log D_{L_{a,b}}\asymp \ell\log\ell$, is:
$$
\boxed{\;\sum_{(a,b)\ne 0}\Bigl|\sum_{\substack{q\le Q\\q\equiv 1(\ell)}}\chi_{a,b}(q)\Bigr|^{2} \;\ll\; \ell^2\cdot N(Q,\ell)\,(\log Q)^{-A}\;}
$$
**uniformly in primes $\ell$ with**
$$
\ell \;\le\; \frac{c\,\log Q}{(\log\log Q)^{2}\log\log\log Q},
$$
**for any fixed $A>0$**, *unconditionally modulo at most one exceptional modulus* $\ell$ (the Siegel zero is absorbed by enlarging $A$ on the complement, or removed at the cost of ineffectivity by Siegel's theorem applied once).

This is exactly the log-free zero-density input: the second-moment-style bound coming from summing
$$
\sum_\chi N_\chi(\sigma,T)\;\ll\;(qT)^{c(1-\sigma)}
$$
over the family of $\chi_{a,b}$, where $q\le \ell^{O(1)}$ is the analytic conductor.

So the answer to **(1)** is: $M(Q,\ell)\ll N(Q,\ell)(\log Q)^{-A}$, by **Thorner–Zaman 2018 (Theorem 1.2 and its zero-density precursor, their Theorem 2.1, the log-free zero density)**, valid for $\ell$ up to $\log Q/(\log\log Q)^{2+o(1)}$. BFI 1986 ("Primes in arithmetic progressions to large moduli, II") does *not* give $|S|\ll \log Q/\ell$ here — BFI is about moduli of Dirichlet characters, not about the family $\chi_{a,b}$ on $\mathbb Q(\zeta_\ell)$. The Phase 32 attribution is incorrect.

---

## (2) Your computation

Substituting $N\asymp Q/(\ell\log Q)$:
$$
|B_{1/2}| \;\le\; \frac{4\ell^2 M(Q,\ell)}{N^2}\;\ll\; \frac{4\ell^2 \cdot N(\log Q)^{-A}}{N^2}\;=\;\frac{4\ell^2(\log Q)^{-A}}{N}\;\asymp\;\frac{4\ell^{3}(\log Q)^{1-A}}{Q}.
$$
For $\ell\le(\log Q)^B$ and any $A>3B+1$ this is $o(1)$, hence $|B_{1/2}|=0$ for $Q\ge Q_0(A,B)$.

**Your computation is correct.** Provided the 2nd moment bound holds at the claimed strength, $B_{1/2}=\emptyset$ unconditionally for $Q$ large, and PHNC at threshold $1/2$ is immediate — no Plünnecke–Ruzsa, no line-generation lemma. The whole sumset apparatus is overkill *in this range*.

---

## (3) The seam — and this is the real point

Here is where rigor forces a careful statement. Thorner–Zaman 2018, Theorem 1.1, requires
$$
\log Q \;\ge\; C(\log D_L)(\log\log D_L)^{2}
$$
to deliver the log-free conclusion. With $\log D_{L_{a,b}}\asymp \ell\log\ell$, this is
$$
\ell\log\ell\,(\log\log(\ell\log\ell))^{2}\;\le\;C^{-1}\log Q,
$$
i.e.
$$
\ell\;\le\;\frac{\log Q}{(\log\log Q)^{2+o(1)}}.
$$
This **does** cover $\ell\le(\log Q)^B$ for every fixed $B$, since $(\log Q)^B\ll \log Q/(\log\log Q)^{2+o(1)}$ is *false* — wait. Let me redo this honestly.

For $\ell=(\log Q)^B$ with $B>1$, we have $\ell\log\ell\asymp(\log Q)^B\log\log Q$, which **exceeds** $\log Q$. The Thorner–Zaman log-free hypothesis fails for any $B>1$.

For $B=1$ exactly, $\ell\log\ell\sim(\log Q)\log\log Q$, also fails.

For $B<1$, $\ell\log\ell\asymp(\log Q)^B\log\log Q\ll\log Q$ and the hypothesis holds with room to spare.

So the **honest range** of my theorem with Zaman is
$$
\boxed{\;\ell \;\le\; (\log Q)^{1-\varepsilon}\quad\text{for any fixed }\varepsilon>0\;}
$$
with the implied constant depending on $\varepsilon$ and $A$. This **does not** reach $\ell\le(\log Q)^B$ for $B\ge 1$.

The Lagarias–Odlyzko 1977 effective Chebotarev barrier is at exactly the same place: error $\ll Q\exp(-c\sqrt{\log Q/(\ell\log\ell)})$ becomes useless once $\ell\log\ell\gtrsim\log Q$, i.e. at $\ell\sim\log Q/\log\log Q$. Thorner–Zaman matches this up to $(\log\log Q)^{1+o(1)}$ savings — it is *not* a barrier-crossing theorem; it is a constant-improvement-and-log-free theorem inside the LO range, plus uniformity over families.

### The seam, named exactly

- **Lower regime, $(\log Q)^{1/2-\delta}<\ell\le(\log Q)^{1-\varepsilon}$**: Thorner–Zaman 2018 closes PHNC at threshold $1/2$ directly via your computation. $|B_{1/2}|=0$ for $Q$ large. No additive combinatorics needed.

- **Upper regime, $(\log Q)^{1-\varepsilon}<\ell\le(\log Q)^{B}$ for $B\ge 1$**: Thorner–Zaman does **not** apply. Neither does GRH-free LO. Neither does BFI 1986 (wrong category of moduli). This is a genuine seam.

What bridges it is **not** anything in my work with Zaman. The candidate bridges are:

(i) Conditional on GRH for Hecke L-functions of $K$, the 2nd moment bound holds with $(\log Q)^{O(1)}$ error and the entire range $\ell\le(\log Q)^B$ is covered. This is unconditional only on GRH.

(ii) Unconditionally, the only way I know to push past $(\log Q)^{1-\varepsilon}$ is the **additive-combinatorial** route you allude to: control $|B_T|$ for $T$ bounded away from $0$ via the Plünnecke–Ruzsa / line-generation argument, using only the Bombieri–Vinogradov–type input on $\sum_q\chi_{a,b}(q)$ that survives in the larger $\ell$ regime — namely the trivial-orthogonality bound
$$
M(Q,\ell)\;\ll\;\ell^2\cdot \frac{Q^2}{\ell^2(\log Q)^2}\cdot(\text{savings})
$$
where the savings come from large-sieve inequalities for $\ell$-th power residue symbols (Heath-Brown 1995, "A mean value estimate for real character sums"; Onodera 2014; Goldmakher–Louvel 2013 "A quadratic large sieve inequality over number fields"). These give power-savings *on average over $(a,b)$* but not the $(\log Q)^{-A}$ savings, so they bound $|B_T|$ only for $T$ bounded away from $1$, not for $T=1/2$ with $|B_{1/2}|=0$.

(iii) The Heath-Brown cubic large sieve and its $\ell$-th power generalizations give, in our 2nd moment language,
$$
M(Q,\ell)\;\ll_{\varepsilon}\;(Q\ell)^{\varepsilon}\bigl(Q + \ell^{2}\bigr)\cdot \frac{Q}{\ell^{2}}
$$
(schematically), which beats trivial only when $\ell\ll Q^{1/2}$ — useful but still not delivering $|B_{1/2}|=0$ in the polylog regime $\ell\le(\log Q)^B$.

---

## Verdicts

1. **(1)** Best unconditional 2nd-moment bound is $M(Q,\ell)\ll N(Q,\ell)(\log Q)^{-A}$, from **Thorner–Zaman, "A unified and improved Chebotarev density theorem," Algebra & Number Theory 13 (2019), 1039–1068**, valid for $\ell\le(\log Q)^{1-\varepsilon}$. The Phase 32 BFI 1986 attribution is wrong.

2. **(2)** Your computation is correct **inside the Thorner–Zaman range**. There $|B_{1/2}|=0$ for $Q$ large, and the additive-combinatorial machinery is not needed. PHNC at threshold $1/2$ closes directly.

3. **(3)** Thorner–Zaman does **not** extend to $\ell\le(\log Q)^B$ for $B\ge 1$. The hypothesis $\log Q\ge C(\log D_L)(\log\log D_L)^2$ with $\log D_L\asymp\ell\log\ell$ caps us at $\ell\le\log Q/(\log\log Q)^{2+o(1)}$, i.e. $\ell\le(\log Q)^{1-\varepsilon}$. We do not break the LO barrier; we sharpen inside it. **The seam between $(\log Q)^{1-\varepsilon}$ and $(\log Q)^B$ is real, and nothing in my work with Zaman bridges it.** Bridging requires either GRH or the additive-combinatorial argument with a weaker threshold $T$ bounded away from $1$.

If your synthesis depends on $|B_{1/2}|=0$ uniformly to $\ell=(\log Q)^B$ for $B>1$ unconditionally, that claim is false as stated. If your synthesis only needs $\ell\le(\log Q)^{1-\varepsilon}$, then Thorner–Zaman alone suffices and the rest of the apparatus is decorative in that range.