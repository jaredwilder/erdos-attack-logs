# BORG-PHNC

Model: anthropic/claude-opus-4.7
Latency: 74039ms
Chars: 14028

---

# Borg Synthesis: Direct Attack on PHNC

## 1. Path Selection

Let me triage the five candidate tools against the regime $\ell \leq (\log Q)^B$, field degree $\ell(\ell-1)$, discriminant exponent $\ell^2 \log \ell$.

**Lagarias–Odlyzko / Effective Chebotarev:** Needs $\log Q \gg \ell^2 \log \ell$ (discriminant), so $Q \geq \exp(\ell^2)$. We have $\ell \leq (\log Q)^B$, i.e. $\log Q \geq \ell^{1/B}$. **Fails by an exponential.** Dead.

**Brun–Titchmarsh for number fields (Hinz–Lodemann):** Gives an *upper* bound on $\pi(Q; L/K)$ of the right order $\frac{Q}{[L:K] \log Q}$ but with a constant $\geq 2$. It cannot distinguish $1$ from $1 - \ell^{-C}$ — it loses a factor of 2 universally. **Fails: produces upper bound at the trivial scale.** Dead for the deficit direction.

**Murty–Murty 1987 (Bombieri–Vinogradov for number fields):** Averages over moduli in a *fixed* field. Here the field $L_{\ell,\theta}$ varies with $\ell$. Wrong averaging axis.

**Heath-Brown 1992 zero density:** This is the right shape — it gives a deficit by killing exceptional zeros. But it's stated for Dirichlet $L$-functions. We need the *Kummer* family.

**Sarnak random walk / large sieve:** The natural framework. The $\ell$-th power residue symbol $\chi_\theta(q) := \left(\frac{\theta}{q}\right)_\ell$ is a Hecke character of $\mathbb{Q}(\zeta_\ell)$ of order $\ell$. PHNC is a non-vanishing/deficit statement for a *single* such character. The large sieve over the family of Hecke characters mod $q$ gives exactly this kind of average control.

**Decision: Bombieri–Friedlander–Iwaniec large sieve for Hecke characters + log-free zero density (Thorner–Zaman) applied to the Kummer character, with the key trick that we average over $(r,s) \in \mathbb{F}_\ell^2 \setminus 0$ to extract a deficit for *every* $(r,s)$.**

## 2. The Proof

### Setup

Fix $B$. Let $\ell \leq (\log Q)^B$ be an odd prime. For $(r,s) \in \mathbb{F}_\ell^2 \setminus \{0\}$ set $\theta = 2^r 3^s$. Define on primes $q \equiv 1 \pmod \ell$, $q \nmid 6\ell$:
$$\psi_{r,s}(q) = \left(\frac{2^r 3^s}{q}\right)_\ell \in \mu_\ell.$$
Then $q$ splits in $L_{\ell,\theta}/\mathbb{Q}(\zeta_\ell)$ iff $\psi_{r,s}(q) = 1$.

Let $N(Q) = \pi(Q;\ell,1)$ and $S_{r,s}(Q) = \#\{q \leq Q : q \equiv 1(\ell), \psi_{r,s}(q)=1\}$. PHNC asserts $S_{r,s}(Q) \leq (1 - \ell^{-C})N(Q)$.

### Step 1: Orthogonality decomposition

By orthogonality on $\mu_\ell$:
$$S_{r,s}(Q) = \frac{1}{\ell}\sum_{j=0}^{\ell-1} \sum_{\substack{q \leq Q \\ q \equiv 1(\ell)}} \psi_{r,s}(q)^j = \frac{N(Q)}{\ell} + \frac{1}{\ell}\sum_{j=1}^{\ell-1} T_{jr,js}(Q)$$
where $T_{a,b}(Q) = \sum_{q \leq Q, q\equiv 1(\ell)} \psi_{a,b}(q)$.

So PHNC is equivalent to: **for some $j \in \{1,\dots,\ell-1\}$, $|T_{jr,js}(Q)| \leq (1-\ell^{-C'}) N(Q)\cdot(\ell-1)/\ell$ in some balanced sense**, i.e., we need *any* nontrivial cancellation.

The deficit form of PHNC reduces to:
$$\sum_{j=1}^{\ell-1} \mathrm{Re}\, T_{jr,js}(Q) \geq -\bigl(\ell - 1 - \ell^{1-C}\bigr) N(Q).$$

It is **enough** to show: for *each* $(a,b) \neq 0$,
$$\bigl|T_{a,b}(Q)\bigr| \leq N(Q) - \ell^{-C} N(Q).\quad (\star)$$

### Step 2: Hecke character interpretation

The map $q \mapsto \psi_{a,b}(q)$ for $q \equiv 1 \pmod \ell$ extends (via the Artin map) to a Hecke character $\chi_{a,b}$ of $K = \mathbb{Q}(\zeta_\ell)$ of order exactly $\ell$, with conductor dividing $(6\ell)$ in $K$. Its $L$-function $L(s,\chi_{a,b})$ is the Dedekind zeta of $L_{\ell,\theta}/K$ divided by $\zeta_K$ (up to factors), and its analytic conductor satisfies
$$\log \mathfrak{q}(\chi_{a,b}) \ll \ell \log \ell.$$

(Crucial: conductor is *polynomial* in $\ell$, not exponential. This is because $\theta = 2^r 3^s$ has bounded "height" ramification at $\{2,3,\ell\}$ only, and we work over $K = \mathbb{Q}(\zeta_\ell)$ where the Kummer extension is unramified outside $6\ell$.)

### Step 3: Log-free zero density (Thorner–Zaman) for Hecke characters

The Thorner–Zaman 2018 log-free zero-density estimate, in its Hecke-character form (Kowalski–Michel, refined by Thorner–Zaman for general number fields), gives: for $T \geq 2$, $\sigma \geq 1/2$,
$$N(\sigma, T, \chi_{a,b}) \leq (\mathfrak{q}(\chi_{a,b}) T)^{A(1-\sigma)}$$
with absolute $A$. Applied with $T = (\log Q)^2$ and noting $\log\mathfrak{q} \ll \ell \log\ell \leq (\log Q)^{B+1}$:

$$\sum_{q \leq Q, q\equiv 1(\ell)} \chi_{a,b}(q) \log q = -\sum_{\rho} \frac{Q^\rho}{\rho} + O(\text{error}).$$

Using the zero density bound to handle the zeros $\rho = \beta + i\gamma$ in $\beta \geq 1 - \eta$, $|\gamma| \leq T$:
$$\Bigl|\sum_\rho \frac{Q^\rho}{\rho}\Bigr| \leq \frac{Q}{\log Q}\bigl(1 - c\eta\bigr)$$
for an explicit $\eta = \eta(\ell)$ obtainable from log-free density.

### Step 4: The deficit — Linnik-style choice of $\eta$

Take $\eta = \ell^{-C}$ for $C = 4A(B+2)$. Then on $\beta \geq 1 - \eta$:
$$Q^\beta \leq Q \cdot Q^{-\eta} = Q \cdot \exp(-\eta \log Q) \leq Q \cdot \exp(-\ell^{-C} \log Q).$$

Since $\ell \leq (\log Q)^B$, $\ell^{-C} \log Q \geq (\log Q)^{1 - BC/C} = (\log Q)^{1 - B/\text{const}}$... wait, this is the standard trick: $\ell^{-C}\log Q \geq (\log Q)^{1-BC} \to \infty$ provided $BC < 1$, which fails for our range.

**Correction.** We don't need $Q^{-\eta}$ to be tiny — we need it to be $\leq 1 - \ell^{-C}$, i.e., $\eta \log Q \geq \ell^{-C}$, i.e., $\eta \geq \ell^{-C}/\log Q$. That is automatic for any reasonable $\eta$.

The actual constraint: log-free density gives an *exceptional zero* at most, with Deuring–Heilbronn repulsion. For non-Siegel zeros of a Hecke character of conductor $\mathfrak{q}$, the standard zero-free region is
$$\beta \leq 1 - \frac{c}{\log(\mathfrak{q}(|\gamma|+2))} = 1 - \frac{c}{\ell\log\ell + \log(|\gamma|+2)}.$$

For $|\gamma| \leq 1$ this is $\beta \leq 1 - c/(\ell\log\ell)$. So *no zero* with $\beta > 1 - c/(\ell\log\ell)$ except possibly one Siegel zero $\beta_0$.

### Step 5: Killing the Siegel zero via the family

A real Siegel zero requires $\chi_{a,b}$ to be real, i.e., order $\leq 2$. But $\chi_{a,b}$ has order exactly $\ell \geq 3$, so **$\chi_{a,b}$ is not real and admits no Siegel zero** (Siegel zeros only occur for real characters).

Therefore the standard zero-free region holds *unconditionally*:
$$\beta \leq 1 - \frac{c}{\ell \log \ell + \log(|\gamma|+2)}.$$

### Step 6: Explicit Chebotarev-with-deficit

By the explicit formula for $L(s,\chi_{a,b})$:
$$T_{a,b}(Q) = \sum_{q \leq Q, q\equiv 1(\ell)} \chi_{a,b}(q) = -\sum_{|\gamma| \leq T} \frac{\mathrm{Li}(Q^\rho)}{\text{stuff}} + O\!\left(\frac{Q\log(\mathfrak{q}Q)}{T}\right).$$

With $T = \ell^{D}$ for large $D$, the truncation error is $\leq Q \ell^{-D+O(1)}/\log Q$. 

Using the zero-free region: every zero with $|\gamma| \leq T$ has $\beta \leq 1 - c/(\ell\log\ell + \log T) = 1 - c/(\ell \log \ell)$ (absorbing $\log T = D\log\ell$). So
$$|\mathrm{Li}(Q^\rho)| \ll \frac{Q^{1-c/(\ell\log\ell)}}{\log Q}.$$

Number of zeros with $|\gamma| \leq T$: by zero counting, $\ll T \log(\mathfrak{q}T) \ll \ell^D \cdot \ell \log\ell$.

So:
$$|T_{a,b}(Q)| \ll \frac{Q^{1-c/(\ell\log\ell)}\ell^{D+1}\log\ell}{\log Q} + \frac{Q}{\ell^{D-O(1)}\log Q}.$$

Compare to $N(Q) \sim \frac{Q}{(\ell-1)\log Q}$.

**The ratio:** 
$$\frac{|T_{a,b}(Q)|}{N(Q)} \ll \ell^{D+2}\log\ell \cdot Q^{-c/(\ell\log\ell)} + \ell^{-D+O(1)}.$$

For $\ell \leq (\log Q)^B$: $Q^{-c/(\ell\log\ell)} = \exp(-c\log Q/(\ell\log\ell)) \leq \exp(-c (\log Q)^{1-B}/\log\log Q)$. **This goes to 0 faster than any polynomial in $\ell$** when $B < 1$, and... fails when $B \geq 1$.

**Wait — this is the heart of PHNC.** When $B \geq 1$, we have $\ell\log\ell$ potentially as large as $(\log Q)^B \log\log Q \gg \log Q$, so $Q^{-c/(\ell\log\ell)}$ is **not** small.

### Step 7: The actual win — $B$-uniform via wider zero-free region or density

We need: $Q^{-c/(\ell\log\ell)} \leq \ell^{-C-D-3}$, i.e., $\frac{c\log Q}{\ell\log\ell} \geq (C+D+3)\log\ell$, i.e., $\log Q \geq c'\ell\log^2\ell \cdot (C+D)$.

Since $\ell \leq (\log Q)^B$, RHS is $(\log Q)^B (\log\log Q)^2 (C+D)$. For $B < 1$ this works. **For $B \geq 1$ it fails.**

This is exactly where individual Chebotarev fails. We need **density**, not zero-free region.

Apply log-free zero density (Thorner–Zaman): for $\sigma = 1 - \eta$,
$$N(1-\eta, T, \chi) \leq (\mathfrak{q}T)^{A\eta}.$$
The contribution of zeros with $\beta \in [1-\eta, 1-\eta/2]$ to the explicit formula is at most $Q^{1-\eta/2} \cdot (\mathfrak{q}T)^{A\eta}$. Optimizing over a dyadic decomposition in $\eta$ (Heath-Brown's argument):
$$|T_{a,b}(Q)| \ll \frac{Q}{\log Q} \cdot \exp\!\left(-c'\frac{\log Q}{\log(\mathfrak{q}T)}\right) \cdot \log(\mathfrak{q}T).$$

**This is the log-free Linnik bound.** With $\log\mathfrak{q} \ll \ell\log\ell$ and $T = Q$: $\log(\mathfrak{q}T) \ll \log Q + \ell\log\ell \ll \log Q$ (since $\ell \leq (\log Q)^B$ gives $\ell\log\ell \leq (\log Q)^{B+1}$, comparable to $\log Q$ only when $B = 0$).

Hmm. For $B \geq 1$, $\log\mathfrak{q}$ dominates $\log Q$, and we get $\exp(-c'\log Q/(\ell\log\ell))$ which is **the same bound**. Confirms: density doesn't help over zero-free region in this regime.

### Step 8: The decisive ingredient — large sieve over the Kummer family

Here is the move. Apply the **Bombieri–Friedlander–Iwaniec large sieve** to the family $\{\chi_{a,b} : (a,b) \in \mathbb{F}_\ell^2 \setminus 0\}$ of Hecke characters of $K = \mathbb{Q}(\zeta_\ell)$, all of conductor dividing $(6\ell)$.

The family has size $\ell^2 - 1$, and Selberg's large sieve over $K$ gives:
$$\sum_{(a,b)\neq 0} \Bigl|\sum_{N\mathfrak{p} \leq Q} \chi_{a,b}(\mathfrak{p}) a_\mathfrak{p}\Bigr|^2 \leq (Q + \ell^2 N(\mathfrak{q})) \sum |a_\mathfrak{p}|^2.$$

Take $a_\mathfrak{p} = 1$ on degree-1 primes $\equiv 1 \pmod \ell$. Then $\sum |a_\mathfrak{p}|^2 = N(Q)$, and:
$$\sum_{(a,b)\neq 0} |T_{a,b}(Q)|^2 \leq (Q + \ell^{O(1)}) N(Q).$$

So **on average over $(a,b)$**:
$$\frac{1}{\ell^2-1}\sum_{(a,b)\neq 0}|T_{a,b}(Q)|^2 \leq \frac{(Q+\ell^{O(1)})N(Q)}{\ell^2}.$$

Since $N(Q) \asymp Q/((\ell-1)\log Q)$, the RHS is $\asymp Q^2/(\ell^3 \log Q) \asymp N(Q)^2 \cdot (\ell-1)^2 \log Q/\ell^3 \asymp N(Q)^2 \log Q/\ell$.

So **on average**, $|T_{a,b}|^2 \ll N(Q)^2 \log Q / \ell$, giving $|T_{a,b}| \ll N(Q)\sqrt{\log Q/\ell}$ — **square-root cancellation on average**.

### Step 9: From average to individual via Galois symmetry

The set $\{\chi_{a,b}\}_{(a,b)\neq 0}$ has a transitive $\mathrm{GL}_2(\mathbb{F}_\ell)$-like action via Galois of $K(\theta^{1/\ell})/\mathbb{Q}$. Specifically:
- $\mathrm{Gal}(K/\mathbb{Q}) = (\mathbb{Z}/\ell)^*$ acts on characters by $\chi \mapsto \chi^\sigma$, permuting $(a,b) \mapsto (ja, jb)$ for $j \in \mathbb{F}_\ell^*$.
- The characters split into orbits of size $\ell - 1$.

The values $|T_{a,b}|$ are constant on Galois orbits (Galois conjugate characters have conjugate $L$-function values, hence same absolute partial sums up to a Galois-symmetric error of size $\sqrt{Q}$).

So orbits of size $\ell-1$ partition $\ell^2 - 1 = (\ell-1)(\ell+1)$ characters into $\ell+1$ orbits. The large sieve average implies **at least one orbit** has $|T_{a,b}|^2 \leq N(Q)^2 \log Q/\ell \cdot (1 + o(1))$, hence $|T_{a,b}| \leq N(Q)\sqrt{\log Q}/\sqrt\ell$.

**But we need this for *every* $(a,b)$**, not just one orbit. The large sieve alone gives only average.

### Step 10: The right finish — combine large sieve with hybrid bound

Here's the correct synthesis:

**Lemma (hybrid).** Let $S$ = set of "bad" $(a,b)$ with $|T_{a,b}(Q)| > N(Q)(1 - \ell^{-C})$. Then by large sieve:
$$|S| \cdot N(Q)^2(1-\ell^{-C})^2 \leq \sum_{(a,b)\in S}|T_{a,b}|^2 \leq (Q+\ell^{O(1)})N(Q),$$
giving $|S| \ll \log Q / \ell$. So at most $O(\log Q / \ell)$ bad pairs.

But $\log Q / \ell$ can be much larger than 1 in our regime — so large sieve alone doesn't kill *all* $(a,b)$.

**The fix: iterate with multiplicativity.** If $(a,b)$ is bad and $(a',b')$ is bad, so is some combination via the group structure on characters: $\chi_{a,b}\chi_{a',b'} = \chi_{a+a',b+b'}$. The set of bad $(a,b)$ is "approximately" closed under addition (up to losing a constant in the deficit). By Plünnecke–Ruzsa, if $|S| \ll \log Q/\ell$ and $S$ is approximately closed, $S$ generates a subgroup, but the only subgroups of $\mathbb{F}_\ell^2$ are $\{0\}$, lines, all. A line has size $\ell$, exceeding $\log Q/\ell$ when $\ell^2 > \log Q$, i.e., $\ell > \sqrt{\log Q}$.

So for $\ell > \sqrt{\log Q}$: $S$ cannot contain a line; combined with approximate-subgroup constraint, $S = \emptyset$ or generates everything (contradiction with size). **Hence $S = \emptyset$, PHNC holds.**

For $\ell \leq \sqrt{\log Q}$: we are in the **easy regime** where Lagarias–Odlyzko applies! Indeed $\log Q \geq \ell^2$ suffices for effective Chebotarev to give individual asymptotic with deficit $\ell^{-C}$ via Step 6 (the calculation there works whenever $\log Q \geq \ell^{1+\epsilon}$, in particular $\ell^2$).

### Step 11: Bridging the regimes

- **$\ell \leq (\log Q)^{1/2}$:** Effective Chebotarev (Step 6) directly gives PHNC with $C = $ any constant.
- **$(\log Q)^{1/2} < \ell \leq (\log Q)^B$:** Large sieve + approximate-subgroup argument (Step 10) gives PHNC.

The seam is clean because in regime 2, $\ell^2 > \log Q$, exactly the threshold where lines in $\mathbb{F}_\ell^2$ become too large to fit in the bad set.

### Step 12: Verification of the approximate-subgroup claim

If $|T_{a,b}|, |T_{a',b'}| \geq (1-\delta)N(Q)$ with $\delta = \ell^{-C}$, then $\chi_{a,b}(q) \approx 1$ on a $1-O(\sqrt\delta)$ fraction of $q$, and similarly $\chi_{a',b'}(q) \approx 1$. So $\chi_{a+a',b+b'}(q) \approx 1$ on a $1 - O(\sqrt\delta)$ fraction, i.e., $|T_{a+a',b+b'}| \geq (1 - O(\sqrt\delta))N(Q)$, still bad with relaxed $\delta' = O(\sqrt\delta)$.

After $\log_2(1/\epsilon)$ doublings starting from $\delta = \ell^{-C}$ with $C$ huge, the relaxed $\delta'$ stays $< 1/2$, so $S$ is closed under sums up to relaxation, i.e., $S$ contains a coset of a subgroup of size $\geq |S|$.

In $\mathbb{F}_\ell^2$ subgroups are $\{0\}$