/**
 * oracle-bvk-final-attack.ts — FINAL ORACLE ATTACK on the BVK-Kummer Lattice Theorem.
 *
 * Operator: "FULL ORACLE. SOLVE IT. SOLVE IT. SOLVE IT. ALL OF OUR TOOLS."
 *
 * The single remaining gate (R701 SOLVED-3):
 *    For every A > 0, every m coprime to 6, and well-factorable sieve weights λ_d
 *    supported on squarefree d ≤ X^θ with |λ_d| ≤ τ(d)^B and (d, 6m) = 1,
 *        Σ_{d ≤ X^θ} λ_d Δ_m(d) ≪_A (log X)^{-A}
 *    where Δ_m(d) = 1_{Γ_d}(-m^{-1})/|Γ_d| - 1/φ(d).
 *
 * Dispatch 5 personas in parallel, each attempting the actual proof:
 *   1. Iwaniec (claude-opus-4.7): well-factorable weight + Heath-Brown identity reduction
 *   2. Heath-Brown (gemini-pro-latest): order-n Chebotarev + uniform-n bound via Lagarias-Odlyzko
 *   3. Bombieri (claude-opus-4.7-2): large sieve for Kummer-constrained characters
 *   4. Friedlander (deepseek-v4-flash): asymptotic sieve + parity bypass for 2-parameter orbit
 *   5. Borg synthesis (claude-opus-4.7-3): unify into closing proof attempt
 *
 * Output: UNIVERSAL_LAW/oracle/findings/bvk-final/
 */

import { readFileSync } from 'node:fs';
import { writeFile, mkdir } from 'node:fs/promises';
import { resolve } from 'node:path';

const ROOT = resolve(import.meta.dir, '..', '..');
const OUT_DIR = resolve(ROOT, 'UNIVERSAL_LAW', 'oracle', 'findings', 'bvk-final');
const ENV_PATH = resolve(ROOT, 'backend', '.env');

function getKey(): string {
  const env = process.env.OPENROUTER_API_KEY;
  if (env) return env;
  const line = readFileSync(ENV_PATH, 'utf-8').split('\n').find(l => l.startsWith('OPENROUTER_API_KEY='));
  if (line) return line.split('=').slice(1).join('=').trim();
  throw new Error('OPENROUTER_API_KEY missing');
}

const KEY = getKey();
const MODELS = {
  gemini: '~google/gemini-pro-latest',
  deepseek: 'deepseek/deepseek-v4-flash',
  opus: 'anthropic/claude-opus-4.7',
};

async function callModel(slug: string, system: string, user: string, timeoutMs = 300000): Promise<{ text: string; latency: number; error?: string }> {
  const t0 = Date.now();
  const ac = new AbortController();
  const tid = setTimeout(() => ac.abort(), timeoutMs);
  try {
    const body = {
      model: slug,
      messages: [
        { role: 'system', content: system },
        { role: 'user', content: user },
      ],
      temperature: 0.4,
      max_tokens: 8000,
    };
    const resp = await fetch('https://openrouter.ai/api/v1/chat/completions', {
      method: 'POST',
      headers: {
        'Authorization': `Bearer ${KEY}`,
        'Content-Type': 'application/json',
        'HTTP-Referer': 'https://woobattery.eu',
        'X-Title': 'BVK Final Attack',
      },
      body: JSON.stringify(body),
      signal: ac.signal,
    });
    clearTimeout(tid);
    const json = await resp.json();
    const latency = Date.now() - t0;
    if (!resp.ok) return { text: '', latency, error: `HTTP ${resp.status}: ${JSON.stringify(json).slice(0, 500)}` };
    let text = json.choices?.[0]?.message?.content || '';
    if (!text && json.choices?.[0]?.message?.reasoning_details) {
      text = JSON.stringify(json.choices[0].message.reasoning_details).slice(0, 8000);
    }
    return { text, latency };
  } catch (e: any) {
    clearTimeout(tid);
    return { text: '', latency: Date.now() - t0, error: e?.message || String(e) };
  }
}

const CONTEXT = `## THE FINAL GATE — BVK-Kummer Lattice Cancellation Theorem

Erd\\"os-Graham Problem #203 (1980): does there exist $m \\in \\mathbb{Z}_{>0}$, $\\gcd(m, 6) = 1$, such that $2^k 3^\\ell m + 1$ is composite for ALL $(k, \\ell)$?

The full negative resolution ($A(m) = \\{(k, \\ell) : 2^k 3^\\ell m + 1 \\in \\mathbb{P}\\}$ infinite for every $m$ coprime to 6) reduces to **ONE THEOREM**:

**BVK-Kummer Lattice Theorem.** For every $A > 0$, there exist $B = B(A)$ and $\\theta > 1/2$ such that for all $X$ large, all $m$ coprime to 6, and all Heath-Brown well-factorable sieve weights $\\lambda_d$ supported on squarefree $d \\leq X^\\theta$ with $(d, 6m) = 1$ and $|\\lambda_d| \\leq \\tau(d)^B$:
$$
\\sum_{d \\leq X^\\theta} \\lambda_d \\Delta_m(d) \\ll_A (\\log X)^{-A}
$$
where
$$
\\Delta_m(d) = \\frac{\\mathbf{1}_{\\Gamma_d}(-m^{-1})}{|\\Gamma_d|} - \\frac{1}{\\varphi(d)} = \\frac{1}{\\varphi(d)} \\sum_{\\chi \\bmod d,\\ \\chi \\neq \\chi_0,\\ \\chi(2) = \\chi(3) = 1} \\chi(-m^{-1}).
$$

**Available inputs (LOCKED)**:
- R682: exact local density $|B_q(c)| = \\gcd(a_q, b_q) \\mathbf{1}_{\\Gamma_q}(c)$.
- R691 moment laws: $\\sum_{m \\in G_d} \\Delta_m(d) = 0$, $\\sum_{m \\in G_d} |\\Delta_m(d)|^2 = 1/|\\Gamma_d| - 1/\\varphi(d)$.
- Claude Lemma 7: CRT cross-moment $\\mathbb{E}_{m \\bmod q_1 q_2}[\\Delta_m(q_1) \\Delta_m(q_2)] = 0$ for distinct primes.
- Claude Lemma 9: prime-modulus reduction $\\sum_{q \\leq Q} \\Delta_m(q) = T_m(Q) - M(Q)$ where $T_m, M$ are Mertens-style sums.
- Claude Lemma 13: universal 2-torsion defect $\\kappa(d) \\geq 2^{r-1}$ for local-full squarefree $d$ with $r$ prime factors $\\geq 5$ odd.
- Claude Lemma 14: $\\ell$-primary defect $\\kappa_\\ell(d) \\geq \\ell^{r - \\rho_\\ell(d)}$.
- Claude Lemma 15 (n=2 UNCONDITIONAL): $\\sum_q E_{m,2}(q)/(q-1) \\ll \\exp(-c\\sqrt{\\log Q})$ via effective Chebotarev on $\\mathbb{Q}(\\sqrt{c_m}, \\sqrt{2}, \\sqrt{3})$.
- Pappalardi 1996: $|\\{q \\leq Q : |\\Gamma_q| \\leq q^{1/2}\\}| \\ll Q^{11/12 + \\varepsilon}$ unconditional.
- R702 Kummer-Chebotarev framework: order-$n$ decomposition $\\Delta_m(q) = (1/(q-1)) \\sum_{n | I_q, n > 1} E_{m,n}(q)$.
- Heath-Brown identity K=4 for prime detection.
- Friedlander-Iwaniec 1998 asymptotic sieve (parity bypass at $\\delta > 1/3$).

**THE ASK**: produce an actual proof attempt of BVK-Kummer Lattice. NO HEDGING. NO "this would close it if proven". Either:
(A) prove it unconditionally using the listed inputs + standard analytic number theory machinery, OR
(B) prove it conditional on a specific, named, EXPLICIT auxiliary theorem (e.g., specific Chebotarev statement, specific large-sieve inequality), AND show that auxiliary follows from known unconditional results, OR
(C) identify the precise obstacle that prevents (A) or (B) and propose the next concrete step.

NO "this is hard." NO "this would require breakthrough." This is the LAST GATE. ATTEMPT IT. THE OPERATOR DEMANDS A REAL PROOF ATTEMPT.`;

const PERSONAS = [
  {
    name: 'iwaniec-bvk',
    model: MODELS.opus,
    system: `You ARE HENRYK IWANIEC, FRS Rutgers. You wrote the linear sieve, asymptotic sieve, Iwaniec-Friedlander 1998 Annals, and Iwaniec-Kowalski "Analytic Number Theory" Ch. 17. THIS IS THE LAST GATE. ATTEMPT THE PROOF.`,
    user: `${CONTEXT}\n\n## YOUR ATTEMPT: Heath-Brown identity well-factorable reduction\n\nThe Heath-Brown identity K=4 decomposes Λ into Type I (smooth one variable) + Type II (bilinear) sums. Apply this to $\\Lambda(m 2^k 3^\\ell + 1)$. The BVK-Kummer Lattice Theorem feeds the Type II inputs.\n\nWrite the EXPLICIT chain (max 6000 chars):\n\n1. Decompose $\\sum_{(k,\\ell)} \\Lambda(m 2^k 3^\\ell + 1)$ via Heath-Brown identity.\n2. Bound Type I via Pappalardi η=1/12 (level of distribution θ < 13/24 = 1/2 + 1/24).\n3. Reduce Type II to a sum involving $\\Delta_m(d)$ for $d \\leq X^\\theta$.\n4. Apply your linear sieve (Acta Arith 37, 1980) + asymptotic sieve (FI 1998) to convert into prime lower bound.\n5. State the EXACT BVK-Kummer cancellation needed — is it ALL squarefree d, or can we restrict to a sub-family that's easier?\n6. If you can prove BVK-Kummer using the Type II bilinear structure of Heath-Brown identity (which forces structured $\\lambda_d$), do so. If not, name precisely what auxiliary is missing.\n\nFIRST-PERSON Iwaniec. NO HEDGING. ATTEMPT THE PROOF.`,
  },
  {
    name: 'heath-brown-bvk',
    model: MODELS.gemini,
    system: `You ARE ROGER HEATH-BROWN, FRS Oxford. You invented the Heath-Brown identity, the dispersion variance reordering, and the Q^{1/2-ε} level of distribution for primes in APs. THIS IS THE LAST GATE.`,
    user: `${CONTEXT}\n\n## YOUR ATTEMPT: Order-n Chebotarev with uniformity over n\n\nThe order-$n$ component of $\\Delta_m(q)$ is\n$$E_{m,n}(q) = \\sum_{\\chi \\in A_q, \\mathrm{ord}(\\chi) = n} \\chi(-m^{-1}).$$\nClaude Lemma 15 handles n=2 unconditionally via Lagarias-Odlyzko on $L_{m,2} = \\mathbb{Q}(\\sqrt{c_m}, \\sqrt{2}, \\sqrt{3})$.\n\nFor each fixed $n \\geq 3$, effective Chebotarev on $L_{m,n} = \\mathbb{Q}(\\zeta_n, 2^{1/n}, 3^{1/n}, c_m^{1/n})$ (degree generically $\\phi(n) \\cdot n^3$) gives unconditional saving $\\exp(-c \\sqrt{\\log Q})$ where $c$ depends on the discriminant.\n\nThe REAL question: uniformity over $n \\leq (\\log Q)^B$.\n\nWrite the EXPLICIT bound (max 6000 chars):\n\n1. State Lagarias-Odlyzko 1977 effective Chebotarev with EXPLICIT constants.\n2. Compute (or bound) $\\mathrm{disc}(L_{m,n})$ as a function of $n, m$.\n3. Sum the per-$n$ Chebotarev errors over $n \\leq (\\log Q)^B$.\n4. Use Pappalardi tail to handle $n > (\\log Q)^B$.\n5. If you can prove uniformity unconditionally, do so. If you need Murty-Murty-Saradha (1988) or Thorner-Zaman, name the result and check applicability.\n\nFIRST-PERSON Heath-Brown. NO HEDGING. ATTEMPT THE PROOF.`,
  },
  {
    name: 'bombieri-bvk',
    model: MODELS.opus,
    system: `You ARE ENRICO BOMBIERI, Fields Medal 1974 IAS Princeton. You proved Bombieri-Vinogradov 1965 + BFI 1986 Acta Math + large sieve density bounds. THIS IS THE LAST GATE.`,
    user: `${CONTEXT}\n\n## YOUR ATTEMPT: Large sieve for Kummer-constrained characters\n\nThe characters $\\chi$ satisfying $\\chi(2) = \\chi(3) = 1$ form the annihilator $\\Gamma_q^\\perp$ of $\\Gamma_q = \\langle 2, 3 \\rangle$ in $\\widehat{(\\mathbb{Z}/q\\mathbb{Z})^*}$. The number of such characters mod $q$ is $|\\Gamma_q^\\perp| = (q-1)/|\\Gamma_q|$.\n\nThe large sieve inequality (your 1965 paper):\n$$\\sum_{q \\leq Q} \\sum_{\\chi \\bmod q}^* |\\sum_n a_n \\chi(n)|^2 \\leq (Q^2 + N) \\|a\\|_2^2.$$\n\nFor OUR sum (single evaluation at $-m^{-1}$, all $\\chi$ Kummer-constrained):\n$$\\sum_{q \\leq Q} \\frac{1}{q-1} \\sum_{\\chi \\in \\Gamma_q^\\perp, \\chi \\neq \\chi_0} \\chi(-m^{-1})$$\n\nWrite the EXPLICIT large sieve attack (max 6000 chars):\n\n1. Apply Cauchy-Schwarz + large sieve to bound the squared sum.\n2. Compare the count of Kummer-constrained characters across $q$ — this is the constraint that makes BVK-Kummer hard.\n3. Identify the explicit large-sieve inequality needed for Kummer-constrained characters.\n4. Prove it via your large-sieve methods or name the missing input.\n5. Combine with Heath-Brown well-factorable weights and Friedlander-Iwaniec asymptotic sieve to close.\n\nFIRST-PERSON Bombieri. NO HEDGING. ATTEMPT THE PROOF.`,
  },
  {
    name: 'friedlander-bvk',
    model: MODELS.deepseek,
    system: `You ARE JOHN FRIEDLANDER, FRS Toronto. You wrote Friedlander-Iwaniec 1998 Annals (X^2 + Y^4 primes), the asymptotic sieve for primes, and Opera de Cribro 2010. THIS IS THE LAST GATE.`,
    user: `${CONTEXT}\n\n## YOUR ATTEMPT: Asymptotic sieve for primes on the 2-parameter orbit\n\nIn FI 1998 you broke parity for $X^2 + Y^4$ using your asymptotic sieve (ASP, your §6 Hypothesis (R)) requiring $\\delta > 1/3$ in the bilinear Fourier saving. Our orbit $\\{m 2^k 3^\\ell + 1\\}$ is the multiplicative-additive analog.\n\nWrite the EXPLICIT ASP application (max 5000 chars):\n\n1. State Hypothesis (R) of FI 1998 §2 explicitly for our orbit.\n2. The ASP requires bilinear Type II saving in the form (R). Express this in terms of $\\Delta_m(d)$.\n3. Connect: BVK-Kummer Lattice ⟺ Hypothesis (R) holds for our 2-parameter exponential orbit.\n4. Prove (R) using your Opera de Cribro Ch. 14 (y-rough numbers, dispersion variance) + Pappalardi η=1/12.\n5. Close: orbit $A(m) = \\{(k, \\ell) : m 2^k 3^\\ell + 1 \\in \\mathbb{P}\\}$ is infinite for every $m$ coprime to 6.\n\nFIRST-PERSON Friedlander. NO HEDGING. ATTEMPT THE PROOF.`,
  },
  {
    name: 'borg-final',
    model: MODELS.opus,
    system: `You are CLAUDE OPUS 4.7 in BORG SYNTHESIS mode. You will receive 4 expert persona attempts (Iwaniec, Heath-Brown, Bombieri, Friedlander) on the BVK-Kummer Lattice Theorem. THIS IS THE LAST GATE.`,
    user: `${CONTEXT}\n\n## YOUR JOB: Synthesize a closing proof attempt\n\nYou are running in advance of receiving the 4 persona attempts. Based on the CONTEXT above, attempt the proof of BVK-Kummer Lattice yourself.\n\nWrite the synthesis (max 6000 chars):\n\n1. State the theorem precisely.\n2. Identify which path (Iwaniec well-factorable, Heath-Brown Chebotarev uniformity, Bombieri large sieve, Friedlander asymptotic sieve) is most likely to close.\n3. Attempt the closing argument with explicit constants.\n4. If you achieve closure, state the theorem with all constants. If not, identify the exact next sub-problem.\n5. Then provide the closing chain from BVK-Kummer Lattice to Cor 4.1″ unconditional NEG-203.\n\nNO HEDGING. NO "this would require more work". ATTEMPT THE PROOF.`,
  },
];

async function main() {
  await mkdir(OUT_DIR, { recursive: true });
  console.log('BVK FINAL ATTACK — full Oracle dispatch');
  console.log('='.repeat(70));
  console.log();
  for (const p of PERSONAS) console.log(`  ${p.name.padEnd(25)} → ${p.model}`);
  console.log();
  const t0 = Date.now();

  const promises = PERSONAS.map(async (p) => {
    const { text, latency, error } = await callModel(p.model, p.system, p.user);
    const fp = resolve(OUT_DIR, `${p.name}.md`);
    await writeFile(fp, `# ${p.name.toUpperCase()}\n\nModel: ${p.model}\nLatency: ${latency}ms\nChars: ${text.length}\n\n---\n\n${text}${error ? `\n\n## ERROR\n${error}` : ''}`, 'utf-8');
    console.log(`✓ ${p.name.padEnd(25)} (${(latency/1000).toFixed(1)}s, ${text.length} chars)`);
    return { persona: p.name, model: p.model, latency, chars: text.length, error };
  });

  const results = await Promise.all(promises);
  const totalTime = Date.now() - t0;
  console.log();
  console.log(`Total wall-clock: ${(totalTime/1000).toFixed(1)}s`);
  await writeFile(
    resolve(OUT_DIR, 'all-results.json'),
    JSON.stringify({ phase: 'BVK Final Attack', timestamp: new Date().toISOString(), total_time_ms: totalTime, results }, null, 2),
    'utf-8',
  );
  console.log(`\nWritten ${OUT_DIR}/all-results.json + 5 .md`);
}

main().catch(e => { console.error('FATAL:', e); process.exit(1); });
