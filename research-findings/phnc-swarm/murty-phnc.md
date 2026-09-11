# MURTY-PHNC

Model: deepseek/deepseek-v4-flash
Latency: 81926ms
Chars: 4320

---

I will attempt to prove PHNC using the Murty–Murty (1987) number-field Bombieri–Vinogradov theorem. Let me state the relevant result:

**Murty–Murty (1987).** Let \(K\) be a fixed number field. For any \(\varepsilon>0\) there exists \(C=C(K,\varepsilon)>0\) such that for all \(X\ge 2\),
\[
\sum_{\mathfrak{m}\in\mathcal{O}_K,\, N\mathfrak{m}\le X} \max_{\substack{\mathfrak{p}\text{ prime ideal}\\ \mathfrak{p}\nmid \mathfrak{m}}} \left|\pi_{\mathfrak{p};K}(X; \mathfrak{m}) - \frac{\mathrm{li}(X)}{\varphi_K(\mathfrak{m})}\right| \ll_K X(\log X)^{-C},
\]
where \(\pi_{\mathfrak{p};K}(X;\mathfrak{m})\) counts prime ideals of \(K\) with norm \(\le X\) that lie in a given ray class modulo \(\mathfrak{m}\), and the sum is over integral ideals of norm \(\le X\). (The exact statement is Theorem 1 of Murty–Murty, *A variant of the Bombieri–Vinogradov theorem*, 1987.)

The theorem is an average over moduli and requires the base field \(K\) to be fixed. In our situation, for each prime \(\ell\) we have \(K_\ell=\mathbb{Q}(\zeta_\ell)\) as the base field, and the relevant extension is \(L_{\ell,\theta}=K_\ell(\theta^{1/\ell})\). The field \(K_\ell\) itself varies with \(\ell\); its degree is \(\ell-1\), and its discriminant grows rapidly. Murty–Murty does **not** apply directly because the base field is not fixed; the constants \(C\) in the theorem depend on the field (specifically on its degree, discriminant, and unit group). Even if we could track the dependence, the averaging is over moduli \(\mathfrak{m}\) inside \(K_\ell\), not over \(\ell\). To deduce a pointwise bound for a single \(\ell\) we would need to know the error term for that specific modulus \((\theta)\) and ray class corresponding to the splitting condition. This would require an effective Chebotarev theorem for \(L_{\ell,\theta}/K_\ell\) with an error term that is uniform in \(\ell\). The best known uniform Chebotarev bounds (Lagarias–Odlyzko, Thorner–Zaman) give
\[
\left|\pi_{\mathrm{split}}(Q;L_{\ell,\theta}/K_\ell) - \frac1\ell \pi(Q;K_\ell)\right| \ll Q \exp\!\left(-c\,\frac{\sqrt{\log Q}}{[L_{\ell,\theta}:\mathbb{Q}]^{1/2}}\right) (\log Q)^{O(1)},
\]
where the implied constant depends on the discriminant and degree. For \(L_{\ell,\theta}\) we have \([L_{\ell,\theta}:\mathbb{Q}] = \ell(\ell-1)\asymp \ell^2\). If \(\ell \asymp (\log Q)^B\) with \(B>1/2\), the exponent becomes \(\exp(-c (\log Q)^{1/2-B})\) which tends to \(0\) as \(Q\to\infty\); the error term dominates the main term. Thus the effective Chebotarev bound becomes trivial and cannot guarantee even a single prime with the non‑splitting property. The deficit \(\ell^{-C}\) required by PHNC is far smaller than the error term in these uniform results.

One might try to use the Murty–Murty theorem after embedding all the fields \(K_\ell\) into a single fixed field (e.g., the compositum of \(\mathbb{Q}(\zeta_\ell)\) for \(\ell\le (\log Q)^B\)). That compositum has degree roughly \((\log Q)^{B\log\log Q}\), which is super‑polynomial in \(\log Q\), and the discriminant becomes astronomical. The Bombieri–Vinogradov theorem for such a field would have constants that depend hopelessly on the field, and the averaging would be over moduli whose norms are far too large to be useful.

Therefore, the Murty–Murty number‑field Bombieri–Vinogradov theorem does **not** prove PHNC. The essential obstruction is that the base field \(K_\ell\) grows with \(\ell\), and no known analytic tool supplies the needed uniformity when \(\ell\) is as large as a power of \(\log Q\). What is required is a **Chebotarev–Brun–Titchmarsh** bound for the Kummer extensions \(L_{\ell,\theta}/\mathbb{Q}(\zeta_\ell)\) that gives an upper bound of the form
\[
\pi_{\mathrm{split}}(Q;L_{\ell,\theta}/\mathbb{Q}(\zeta_\ell)) \le (1-\ell^{-C})\,\pi(Q;\ell,1)
\]
**for every** \(\ell\le (\log Q)^B\). This is precisely the statement of PHNC. To prove it one would need either:

- A zero‑density estimate for the Dedekind zeta functions \(\zeta_{L_{\ell,\theta}}(s)\) that is uniform in \(\ell\) up to \((\log Q)^B\) and yields a zero‑free region large enough to give a power saving in \(Q\), or  
- A completely new method that does not rely on analytic continuation beyond the region where the zeta function is well‑behaved.

Neither is currently available. Hence PHNC remains open.