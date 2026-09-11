/**
 * oracle-phnc-largesieve-bound-swarm.ts — Sharp swarm dispatch on the EXACT large-sieve question.
 *
 * Question: what is the BEST UNCONDITIONAL bound on |S| = {(a,b) != 0: |E_q chi_{a,b}(q)| >= 1/2}
 * for prime ell in (log Q)^(1/2-delta) < ell <= (log Q)^B?
 *
 * Phase 32 Borg claim: |S| << log Q / ell.
 * Claude direct math: bilinear orthogonality + PNT-AP gives |S| <= 16 C_0 ell log Q, off by ell^2.
 *
 * Which is right? Cite specific theorems with attribution.
 */

import { readFileSync } from 'node:fs';
import { writeFile, mkdir } from 'node:fs/promises';
import { resolve } from 'node:path';

const ROOT = resolve(import.meta.dir, '..', '..');
const OUT_DIR = resolve(ROOT, 'UNIVERSAL_LAW', 'oracle', 'findings', 'phnc-largesieve-swarm');
const ENV_PATH = resolve(ROOT, 'backend', '.env');

function getKey(): string {
  const env = process.env.OPENROUTER_API_KEY;
  if (env) return env;
  const line = readFileSync(ENV_PATH, 'utf-8').split('\n').find(l => l.startsWith('OPENROUTER_API_KEY='));
  if (line) return line.split('=').slice(1).join('=').trim();
  throw new Error('OPENROUTER_API_KEY missing');
}

const KEY = getKey();

async function callModel(slug: string, system: string, user: string, timeoutMs = 360000): Promise<{ text: string; latency: number; error?: string }> {
  const t0 = Date.now();
  const ac = new AbortController();
  const tid = setTimeout(() => ac.abort(), timeoutMs);
  try {
    const resp = await fetch('https://openrouter.ai/api/v1/chat/completions', {
      method: 'POST',
      headers: {
        'Authorization': `Bearer ${KEY}`,
        'Content-Type': 'application/json',
        'HTTP-Referer': 'https://woobattery.eu',
        'X-Title': 'PHNC LargeSieve Bound',
      },
      body: JSON.stringify({
        model: slug,
        messages: [
          { role: 'system', content: system },
          { role: 'user', content: user },
        ],
        temperature: 0.4,
        max_tokens: 32000,
      }),
      signal: ac.signal,
    });
    clearTimeout(tid);
    const json = await resp.json();
    const latency = Date.now() - t0;
    if (!resp.ok) return { text: '', latency, error: `HTTP ${resp.status}: ${JSON.stringify(json).slice(0, 400)}` };
    let text = json.choices?.[0]?.message?.content || '';
    if (!text && json.choices?.[0]?.message?.reasoning_details) {
      text = JSON.stringify(json.choices[0].message.reasoning_details).slice(0, 32000);
    }
    return { text, latency };
  } catch (e: any) {
    clearTimeout(tid);
    return { text: '', latency: Date.now() - t0, error: e?.message || String(e) };
  }
}

const SHARP_PROMPT = `## EXACT QUESTION (no hedging, no preamble, just give the math)

**Setup.**
- $K = \\mathbb{Q}(\\zeta_\\ell)$ for prime $\\ell$.
- For $(a,b) \\in \\mathbb{F}_\\ell^2 \\setminus \\{(0,0)\\}$, the Hecke character $\\chi_{a,b}(q) = (2^a 3^b/q)_\\ell \\in \\mu_\\ell$ on primes $q \\equiv 1 \\pmod \\ell$, $q \\nmid 6\\ell$.
- $N(Q,\\ell) := \\pi(Q;\\ell,1) = $ #{primes $q \\le Q$ with $q \\equiv 1 \\pmod \\ell$}. By PNT-AP / Siegel-Walfisz, $N(Q,\\ell) \\sim Q/((\\ell-1)\\log Q)$ for $\\ell \\le (\\log Q)^B$.
- BAD set at threshold $T \\in (0,1)$: $B_T := \\{(a,b) \\ne 0 : |\\mathbb{E}_{q \\le Q, q\\equiv 1(\\ell)} \\chi_{a,b}(q)| \\ge 1 - T\\}$.

**The question.** What is the BEST UNCONDITIONAL upper bound on $|B_{1/2}|$ uniform in prime $\\ell$ in the range $(\\log Q)^{1/2-\\delta} < \\ell \\le (\\log Q)^B$? Specifically:

### (1) Direct orthogonality + Cauchy-Schwarz computation

$\\chi_{a,b}(q) = \\zeta_\\ell^{a u_q + b v_q}$ where $u_q = \\log_g 2 \\bmod \\ell$, $v_q = \\log_g 3 \\bmod \\ell$ for primitive root $g$ of $\\mathbb{F}_q^*$. By orthogonality of characters of $\\mathbb{F}_\\ell^2$,
$$
\\sum_{(a,b) \\ne 0} \\biggl|\\sum_{q \\le Q,\\, q \\equiv 1(\\ell)} \\chi_{a,b}(q)\\biggr|^2 = \\ell^2 \\sum_{(u,v) \\in \\mathbb{F}_\\ell^2} \\mathcal{C}(u,v)^2 - N(Q,\\ell)^2 = \\ell^2 \\sum_{(u,v)} (\\mathcal{C}(u,v) - N/\\ell^2)^2
$$
where $\\mathcal{C}(u,v) = \\#\\{q \\le Q : (u_q, v_q) = (u,v)\\}$.

If $(a,b) \\in B_{1/2}$, then $|\\sum_q \\chi_{a,b}(q)|^2 \\ge N^2/4$. Hence:
$$
|B_{1/2}| \\cdot N^2/4 \\le \\ell^2 \\sum_{(u,v)} (\\mathcal{C}(u,v) - N/\\ell^2)^2.
$$
The RHS is the **second moment of prime discrepancy** in the Kummer-Frobenius classes $(u,v) \\in \\mathbb{F}_\\ell^2$.

**Question (1):** What is the best unconditional bound on $\\sum_{(u,v)} (\\mathcal{C}(u,v) - N/\\ell^2)^2$ uniform in prime $\\ell$ in the polylog range? Cite specific theorems with attribution (Bombieri 1965 large sieve? Heath-Brown 1995 large sieve for $\\ell$-th power residue symbols? Bombieri-Friedlander-Iwaniec 1986? Thorner-Zaman 2017/2019 log-free zero density? Murty-Murty 1987?).

### (2) Resulting bound on $|B_{1/2}|$

From (1), $|B_{1/2}| \\le 4 \\ell^2 \\cdot [\\text{bound on 2nd moment}] / N^2$. With $N \\asymp Q/(\\ell \\log Q)$, what does this give?

**Specific check:** Phase 32 Borg synthesis claimed "BFI 1986 gives $|S| \\ll \\log Q/\\ell$". Is this correct, and if so, from which exact theorem?

**My (Claude) direct attempt:** with 2nd moment bound $\\ll N (\\log Q)^{-A}$ (from Thorner-Zaman log-free zero density),
$|B_{1/2}| \\le 4 \\ell^2 \\cdot N (\\log Q)^{-A} / N^2 = 4 \\ell^2 (\\log Q)^{-A} / N \\asymp 4 \\ell^3 (\\log Q)^{1-A}/Q$.

For $\\ell \\le (\\log Q)^B$ and $A > 3B + 1$, this is $\\le (\\log Q)^{3B+1-A}/Q \\to 0$. **So $|B_{1/2}| = 0$ for $Q$ large enough.**

**Question (2):** Is my computation correct? If yes, then PHNC holds trivially via Thorner-Zaman alone, no need for BFI + Plünnecke-Ruzsa + line generation.

### (3) The seam — does Thorner-Zaman cover $\\ell \\le (\\log Q)^B$ for any $B$?

Thorner-Zaman 2017 (or similar log-free zero density for Hecke L-functions on $\\mathbb{Q}(\\zeta_\\ell)$) gives effective Chebotarev with error $\\ll N (\\log Q)^{-A}$ for **what range of $\\ell$**?

The Hecke character $\\chi_{a,b}$ on $K = \\mathbb{Q}(\\zeta_\\ell)$ has conductor norm $\\le \\ell^{O(1)}$ (since 2 and 3 are unramified in $K$ and the character factors through a finite quotient). So $\\log(\\text{cond} \\cdot \\text{disc}(K)) \\le c \\ell \\log \\ell$.

Effective Chebotarev a la LO 1977: error $\\ll N \\exp(-c\\sqrt{\\log Q/(\\ell \\log\\ell)})$. For $\\ell \\le (\\log Q)^{1-\\eps}$, the exponent is $\\ge \\log\\log Q$, so the error is $\\le N (\\log Q)^{-A}$ for any $A$.

**Question (3):** Does the Thorner-Zaman 2017/2019 sharpening extend the range to $\\ell \\le (\\log Q)^B$ for any $B$, or does it still hit the LO barrier at $\\ell \\le (\\log Q)^{1-\\eps}$?

### YOUR JOB

Give a RIGOROUS verdict on questions (1), (2), (3), with specific theorem citations (year, author, title).

If PHNC closes directly via Thorner-Zaman for all $\\ell \\le (\\log Q)^B$, state so explicitly.

If there is a genuine seam between Thorner-Zaman range and a larger $\\ell$ range, name the seam exactly and what bridges it.

Full mathematical rigor. No length limit.`;

const personas = [
  { name: 'iwaniec-largesieve', slug: 'claude-opus-4.7', role: 'Henryk Iwaniec, author of the BFI 1986 large sieve. Approach with full rigor. Cite YOUR papers with year + journal.' },
  { name: 'thorner-tz', slug: 'claude-opus-4.7', role: 'Jesse Thorner, co-author of the 2017/2019 log-free zero density. Approach with full rigor and cite the exact range of uniformity in $\\ell$ that YOUR theorem provides.' },
  { name: 'heath-brown-largesieve', slug: 'claude-opus-4.7', role: 'Roger Heath-Brown, author of the 1995 "A new form of the large sieve" for $\\ell$-th power residue symbols. Approach with full rigor and cite the EXACT form needed for this PHNC application.' },
  { name: 'kowalski-largesieve', slug: '~google/gemini-pro-latest', role: 'Emmanuel Kowalski, co-author of Iwaniec-Kowalski Analytic NT (Chapter 17-18 on large sieve). Identify the exact theorem in Iwaniec-Kowalski that gives the right bound.' },
  { name: 'murty-largesieve', slug: '~google/gemini-pro-latest', role: 'M. Ram Murty, expert on effective Chebotarev. Cite the Murty-Murty 1987 effective Chebotarev paper and its applications to Hecke characters.' },
  { name: 'bombieri-largesieve', slug: 'claude-opus-4.7', role: 'Enrico Bombieri, original author of the 1965 large sieve and co-author of BFI 1986. Approach with full rigor.' },
  { name: 'borg-synth', slug: 'claude-opus-4.7', role: 'Synthesizer — read the question and give the final consolidated verdict. Cite all relevant theorems.' },
];

async function main() {
  await mkdir(OUT_DIR, { recursive: true });
  console.log('=== PHNC LARGE-SIEVE BOUND SWARM ===');
  console.log('Sharp question: what bound on |B_{1/2}| does the literature actually give for ell in polylog range?');
  console.log('');
  console.log(`Dispatching ${personas.length} personas in parallel...`);

  const promises = personas.map(async (p) => {
    const sys = `You are ${p.role}. Show full rigor.`;
    const r = await callModel(p.slug, sys, SHARP_PROMPT, 360000);
    const fp = resolve(OUT_DIR, `${p.name}.md`);
    await writeFile(fp, `# ${p.name.toUpperCase()}\n\nModel: ${p.slug}\nLatency: ${r.latency}ms\nChars: ${r.text.length}\n\n---\n\n${r.text}${r.error ? `\n\n## ERROR\n${r.error}` : ''}`, 'utf-8');
    console.log(`  ✓ ${p.name.padEnd(28)} (${(r.latency/1000).toFixed(1)}s, ${r.text.length} chars${r.error ? ', ERROR' : ''})`);
    return { name: p.name, ...r };
  });

  const results = await Promise.all(promises);
  const valid = results.filter(r => r.text && r.text.length > 200);
  console.log(`\n${valid.length}/${personas.length} valid responses`);
  console.log('DONE');
}

main().catch(e => { console.error('FATAL:', e); process.exit(1); });
