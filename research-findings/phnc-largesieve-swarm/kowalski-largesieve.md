# KOWALSKI-LARGESIEVE

Model: ~google/gemini-pro-latest
Latency: 226488ms
Chars: 7060

---

Speaking as Emmanuel Kowalski. Let us dissect this rigorously. We are dealing with the distribution of primes in Chebotarev classes of a specific family of extensions, or equivalently, character sums of Hecke characters over a fixed number field $K = \mathbb{Q}(\zeta_\ell)$. 

Here is the exact mathematical reality of your three questions.

### (1) Direct orthogonality + 2nd Moment Bound

Your setup correctly identifies that bounding $|B_{1/2}|$ via the second moment is equivalent to bounding the variance of the prime discrepancy across the $\ell^2$ characters of the Galois group $G \cong \mathbb{F}_\ell^2$. 

The characters $\chi_{a,b}(q) = (2^a 3^b/q)_\ell$ are not standard Dirichlet characters over $\mathbb{Q}$; they are Hecke characters of the number field $K = \mathbb{Q}(\zeta_\ell)$. Specifically, they are ray class characters modulo a conductor $\mathfrak{f}$ that divides $6\ell^2$. 

The best unconditional bound for the second moment of such a family comes from the **Large Sieve for number fields**. As derived in **Iwaniec-Kowalski, Theorem 17.4** (and originally by W. Schaal, 1970, *On the Large Sieve Method in Algebraic Number Fields*), the large sieve inequality for Hecke characters modulo $\mathfrak{f}$ is:
$$ \sum_{\chi \bmod \mathfrak{f}} \left| \sum_{\text{Nm}(\mathfrak{q}) \le Q} a_\mathfrak{q} \chi(\mathfrak{q}) \right|^2 \ll (Q + M) \sum_{\text{Nm}(\mathfrak{q}) \le Q} |a_\mathfrak{q}|^2 $$
where $M = D_K \text{Nm}_{K/\mathbb{Q}}(\mathfrak{f})$ is the analytic conductor of the family. 
Here, $D_K = \ell^{\ell-2}$ and $\text{Nm}(\mathfrak{f}) \le (6\ell^2)^{\ell-1}$. Thus, $M \asymp \ell^{3\ell}$. 

Setting $a_\mathfrak{q} = 1$ for degree-1 primes of norm $q \equiv 1 \pmod \ell$ and $0$ otherwise, we have $\sum |a_\mathfrak{q}|^2 = (\ell-1) N(Q,\ell) \sim Q/\log Q$. The sum over $q$ is related to the sum over $\mathfrak{q}$ by a factor of $(\ell-1)$. 

This yields the unconditional 2nd moment bound:
$$ \sum_{(a,b) \in \mathbb{F}_\ell^2} \left| \sum_{q \le Q} \chi_{a,b}(q) \right|^2 \ll \frac{Q + \ell^{3\ell}}{\ell^2} \frac{Q}{\log Q} $$
For $\ell \ll \frac{\log Q}{\log \log Q}$, we have $\ell^{3\ell} \ll Q$, so the variance is bounded by $\ll \frac{Q^2}{\ell^2 \log Q}$. 

**Verdict for (1):** The best unconditional bound on the variance is $\ll \frac{Q^2}{\ell^2 \log Q}$, achieved via the Number Field Large Sieve (Schaal 1970 / IK Theorem 17.4). Log-free zero density estimates (ZDE) bound the *number* of exceptional characters but do not improve the $L^2$ average beyond this Large Sieve bound.

### (2) Resulting bound on $|B_{1/2}|$ and the BFI 1986 Claim

Let us test your computation and the Phase 32 Borg synthesis claim.

**Your computation:** You assumed a 2nd moment bound of $\ll N (\log Q)^{-A}$. If this were true, your algebra $|B_{1/2}| \ll \ell^3 (\log Q)^{1-A}/Q \to 0$ would be correct. **However, the assumption is false.** The true Large Sieve variance bound is $\approx Q^2 / (\ell^2 \log Q)$. 
Plugging the *correct* variance into Chebyshev's inequality gives:
$$ |B_{1/2}| \left(\frac{N}{2}\right)^2 \le \sum_{(a,b)} \left| \sum_q \chi_{a,b}(q) \right|^2 \ll \frac{Q^2}{\ell^2 \log Q} $$
Since $N \asymp \frac{Q}{\ell \log Q}$, this simplifies to:
$$ |B_{1/2}| \ll \frac{Q^2 / (\ell^2 \log Q)}{Q^2 / (\ell^2 \log^2 Q)} = \log Q $$
This bound, $|B_{1/2}| \ll \log Q$, is **trivial** for small $\ell$. Since the total number of characters is $\ell^2$, if $\ell \le (\log Q)^{1/2}$, the bound $\log Q$ is larger than the entire set of characters! It does *not* prove $|B_{1/2}| = 0$.

**The BFI 1986 Claim:** The claim that "BFI 1986 gives $|S| \ll \log Q/\ell$" is a **fundamental category error**. Bombieri-Friedlander-Iwaniec (1986) bounds the dispersion of primes over *varying moduli* $q \le x^{1/2+\delta}$. In our setup, the modulus is *fixed* (the conductor divides $6\ell^2$), and we are summing over the $\ell^2$ characters of this fixed modulus. BFI relies on shifting the sum over moduli to a sum over divisors; it is mathematically impossible to apply it to a fixed modulus. The claim is completely false.

**Verdict for (2):** Your algebra is valid but based on a false premise. The true Large Sieve bound gives $|B_{1/2}| \ll \log Q$, which fails to prove $|B_{1/2}| = 0$. BFI 1986 is entirely inapplicable. PHNC does *not* close trivially here.

### (3) The Seam: Thorner-Zaman and the LO Barrier

You ask if Thorner-Zaman (2017/2019) extends the effective Chebotarev range to $\ell \le (\log Q)^B$ for any $B$. 

**The answer is an emphatic NO.** Thorner-Zaman hits exactly the same analytic conductor barrier as Lagarias-Odlyzko, just with polynomial rather than exponential dependence.

Let us compute the analytic conductor $M$ of the Hecke L-function $L(s, \chi_{a,b})$. As shown above, $M = D_K \text{Nm}(\mathfrak{f}) \asymp \ell^{3\ell}$. Therefore, $\log M \asymp \ell \log \ell$.

For *any* L-function method to yield an asymptotic or a non-trivial bound (whether standard contour integration a la LO 1977, or log-free ZDE a la Zaman 2017 / Thorner-Zaman 2017), the length of the sum $Q$ must strictly exceed the analytic conductor. We require:
$$ \log Q \gg \log M \implies \log Q \gg \ell \log \ell $$
This restricts us to:
$$ \ell \ll \frac{\log Q}{\log \log Q} $$
If you push $\ell$ to the polylog range $\ell = (\log Q)^B$ for $B \ge 1$, then $\log M \asymp (\log Q)^B \log \log Q \gg \log Q$. 

This means $M \gg Q$. You are in the **sub-conductor range**. The length of your sum is logarithmic in the conductor. In this regime, the density of zeros is so high that log-free ZDEs become vacuous. Unconditionally, we cannot rule out the possibility that *every single character* in your family has a zero at $\beta = 1 - \frac{1}{\log Q}$, which would completely destroy the asymptotic and leave the main term and error term indistinguishable. 

*(Note: If you apply Thorner-Zaman 2017 directly to the Dedekind zeta function of the field $E = K(\sqrt[\ell]{2^a 3^b})$, the discriminant is $\log D_E \asymp \ell^2 \log \ell$, which imposes an even worse barrier of $\ell \ll \sqrt{\log Q}$.)*

**Verdict for (3):** There is a massive, mathematically rigorous seam. Thorner-Zaman 2017/2019 does *not* cover $\ell \le (\log Q)^B$ for $B \ge 1$. The absolute barrier for all unconditional L-function methods is $\ell \asymp \frac{\log Q}{\log \log Q}$. 

### Final Summary

1. **Best 2nd moment bound:** $\ll Q^2 / (\ell^2 \log Q)$ via the Number Field Large Sieve (IK Theorem 17.4).
2. **Resulting $|B_{1/2}|$ bound:** $\ll \log Q$. This is trivial for $\ell \le \sqrt{\log Q}$ and does not prove $|B_{1/2}| = 0$. BFI 1986 is a category error and cannot be used.
3. **The Seam:** The seam is exactly at $\ell \asymp \frac{\log Q}{\log \log Q}$. For $\ell = (\log Q)^B$ with $B \ge 1$, the analytic conductor exceeds $Q$. No unconditional analytic method (LO, TZ, or ZDE) can bridge this seam. To cross it unconditionally, one would need breakthrough bilinear bounds for $\ell$-th power residue symbols of massive conductor, which do not currently exist.