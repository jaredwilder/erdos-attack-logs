/**
 * oracle-phnc-swarm-attack.ts — Real OpenRouter SWARM attack on PHNC.
 *
 * Operator: "This goes to the swarm. External models. I'm not accepting this AI weakness."
 *
 * The exact remaining open theorem (R739):
 *   PHNC — Fixed-radical Chebotarev-Brun-Titchmarsh for one-dim Kummer splitting.
 *
 * 6 expert personas, each attacks PHNC via their specialty:
 *   1. Iwaniec (claude-opus-4.7)        — Brun-Titchmarsh + linear sieve
 *   2. Heath-Brown (gemini-pro-latest)  — zero density / log-free Hecke L-functions
 *   3. Bombieri (claude-opus-4.7-2)     — large sieve for Kummer characters
 *   4. Murty (deepseek-v4-flash)        — number-field Chebotarev + Artin L-functions
 *   5. Sarnak (claude-opus-4.7-3)       — expander/random-walk on Kummer quotient
 *   6. Borg synth (claude-opus-4.7-4)   — synthesize attempts into closing path
 */

import { readFileSync } from 'node:fs';
import { writeFile, mkdir } from 'node:fs/promises';
import { resolve } from 'node:path';

const ROOT = resolve(import.meta.dir, '..', '..');
const OUT_DIR = resolve(ROOT, 'UNIVERSAL_LAW', 'oracle', 'findings', 'phnc-swarm');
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
        'X-Title': 'PHNC Swarm Attack',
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

const PHNC_CONTEXT = `## THE EXACT REMAINING OPEN THEOREM — PHNC

### Background (locked architecture, all inputs unconditional except PHNC)

The 46-year-old Erdős-Graham Problem #203 (1980) asks: does there exist $m \\in \\mathbb{Z}_{>0}$ with $\\gcd(m, 6) = 1$ such that $2^k 3^\\ell m + 1$ is composite for every $(k, \\ell) \\in \\mathbb{Z}_{\\geq 0}^2$?

Over 31+ phases of the Oracle pipeline, #203 has been reduced architecturally to a single theorem. The reduction chain is verified:

\\[
\\text{PHNC} \\Rightarrow \\text{KRWS (Kummer Random-Walk Smoothing)} \\Rightarrow \\text{KBV (Kummer-BV)} \\Rightarrow \\text{RTK-SLS} \\Rightarrow \\text{PDLS} \\Rightarrow \\text{BVK} \\Rightarrow \\text{NEG-203}.
\\]

All implications are PROVED. Only PHNC remains.

### THE PHNC THEOREM (the only remaining open gate)

**Theorem (PHNC = Polynomial Hyperplane Non-Concentration / Fixed-Radical Chebotarev-Brun-Titchmarsh).** For every $B > 0$, there exists $C = C(B) > 0$ such that for every odd prime $\\ell \\leq (\\log Q)^B$ and every nonzero $(r, s) \\in \\mathbb{F}_\\ell^2$, setting $\\theta = 2^r 3^s$:

\\[
\\boxed{
\\#\\{q \\leq Q : q \\text{ prime}, q \\equiv 1 \\pmod \\ell, \\theta \\in (\\mathbb{F}_q^*)^\\ell\\}
\\leq
(1 - \\ell^{-C}) \\#\\{q \\leq Q : q \\text{ prime}, q \\equiv 1 \\pmod \\ell\\}.
}
\\]

This is a *very weak* statement:
- It is NOT equidistribution (which would be $1/\\ell$).
- It is NOT square-root cancellation.
- It is NOT even density $1/\\ell$.
- It is JUST a **polynomial deficit** from 100% concentration: the $\\ell$-th power residues of $\\theta$ form at most $(1 - \\ell^{-C})$ of the primes $\\equiv 1 \\bmod \\ell$.

### Equivalent Kummer-splitting formulation

For $\\theta = 2^r 3^s$ with $(r, s) \\neq (0, 0)$, since 2 and 3 are multiplicatively independent, $\\theta \\notin (\\mathbb{Q}^*)^\\ell$. Let $L_{\\ell, \\theta} = \\mathbb{Q}(\\zeta_\\ell, \\theta^{1/\\ell})$, a degree-$\\ell$ extension of $\\mathbb{Q}(\\zeta_\\ell)$.

For primes $q \\nmid 6\\ell$ with $q \\equiv 1 \\pmod \\ell$, $\\theta \\in (\\mathbb{F}_q^*)^\\ell$ iff $q$ splits completely in $L_{\\ell, \\theta}/\\mathbb{Q}(\\zeta_\\ell)$. Expected relative density is $1/\\ell$ by Chebotarev. PHNC requires:

\\[
\\pi_{\\text{split}}(Q; L_{\\ell, \\theta}/\\mathbb{Q}(\\zeta_\\ell)) \\leq (1 - \\ell^{-C}) \\pi(Q; \\ell, 1)
\\]

for $\\ell \\leq (\\log Q)^B$ uniformly.

### Field invariants

- $[L_{\\ell, \\theta} : \\mathbb{Q}] = \\ell(\\ell - 1)$.
- $\\log |\\text{Disc}(L_{\\ell, \\theta})| \\ll \\ell^2 \\log \\ell$.

### Why standard tools don't directly close PHNC

- **Individual effective Chebotarev (Lagarias-Odlyzko 1977)**: gives useful bounds only when $Q$ is exponentially large in a power of $\\ell$. Works for bounded $B$, not arbitrary $B$.
- **Brun-Titchmarsh for number fields (Hinz-Lodemann, Schaal)**: not strong enough in the polylog regime; loses too much in field degree.
- **Heath-Brown 1992 zero density**: fixed Dirichlet family.
- **Murty-Murty 1987 BV for number fields**: fixed field.
- **Thorner-Zaman 2017/2019 log-free zero density**: improved per-field constants but still per-modulus.

### THE ASK

Each persona below attempts PHNC directly with their specialty. NO RESTATING THE REDUCTION. NO HEDGING. ATTEMPT THE PROOF — or identify the exact known theorem that proves it — or identify the obstruction at the level of analytic number theory.

The methodology is: external attack on a precisely-named open theorem, not on the whole #203 story.`;

const PERSONAS = [
  {
    name: 'iwaniec-phnc',
    model: MODELS.opus,
    system: 'You ARE HENRYK IWANIEC, FRS Rutgers. Linear sieve, asymptotic sieve, Iwaniec-Friedlander 1998 Annals, Iwaniec-Kowalski "Analytic Number Theory" Ch. 7-26. THE TARGET IS PHNC.',
    user: `${PHNC_CONTEXT}\n\n## YOUR ATTEMPT — Brun-Titchmarsh / Linear-Sieve route\n\nThe PHNC bound is a UPPER bound, not equidistribution. The Brun-Titchmarsh theorem gives a similar shape for primes in arithmetic progressions. Adapt to the number-field setting on $\\mathbb{Q}(\\zeta_\\ell)$.\n\n1. State the number-field Brun-Titchmarsh (Hinz-Lodemann 1994 or Schaal).\n2. Apply to the relative extension $L_{\\ell, \\theta} / \\mathbb{Q}(\\zeta_\\ell)$.\n3. Identify the explicit constant for the upper bound in terms of $\\ell$ and $\\log Q$.\n4. Does it give $(1 - \\ell^{-C}) \\pi(Q; \\ell, 1)$ uniformly in $\\ell \\leq (\\log Q)^B$?\n5. If yes, write the proof. If no, name precisely what's missing.\n\nFIRST-PERSON Iwaniec. NO HEDGING. ATTEMPT THE PROOF.`,
  },
  {
    name: 'heath-brown-phnc',
    model: MODELS.gemini,
    system: 'You ARE ROGER HEATH-BROWN, FRS Oxford. Zero density estimates for Dirichlet L-functions (Heath-Brown 1992 Acta Math), Heath-Brown identity, dispersion. THE TARGET IS PHNC.',
    user: `${PHNC_CONTEXT}\n\n## YOUR ATTEMPT — Zero density / log-free for Hecke L-functions on $\\mathbb{Q}(\\zeta_\\ell)$\n\n1. State your Heath-Brown 1992 zero density estimate or the appropriate Hecke L-function analog.\n2. Apply to the L-function of the Kummer character $\\chi_{\\ell, r, s}(q) = (2^r 3^s / q)_\\ell$ on $\\mathbb{Q}(\\zeta_\\ell)$.\n3. Identify the explicit dependence on $\\ell$ in the zero-density constants.\n4. Can the saving $\\exp(-c \\sqrt{\\log Q})$ be made uniform in $\\ell \\leq (\\log Q)^B$?\n5. If yes, write the proof of PHNC. If no, name the analytic gap precisely.\n\nFIRST-PERSON Heath-Brown. NO HEDGING. ATTEMPT THE PROOF.`,
  },
  {
    name: 'bombieri-phnc',
    model: MODELS.opus,
    system: 'You ARE ENRICO BOMBIERI, IAS, Fields Medal 1974. Large sieve, Bombieri-Vinogradov, BFI 1986 Acta Math. THE TARGET IS PHNC.',
    user: `${PHNC_CONTEXT}\n\n## YOUR ATTEMPT — Large sieve over Kummer characters\n\n1. State the large sieve inequality for Hecke characters on $\\mathbb{Q}(\\zeta_\\ell)$.\n2. Apply to the family of degree-$\\ell$ Kummer characters $\\chi_{\\ell, r, s}$ for $(r, s) \\neq 0$.\n3. The single-point evaluation issue: PHNC asks about the indicator $\\chi(q) = 1$ at fixed $\\theta$, no averaging variable.\n4. Use Cauchy-Schwarz + character sum bounds; can the large sieve give upper-bound PHNC?\n5. Or invoke your BFI 1986 + Friedlander to prove it directly.\n\nFIRST-PERSON Bombieri. NO HEDGING. ATTEMPT THE PROOF.`,
  },
  {
    name: 'murty-phnc',
    model: MODELS.deepseek,
    system: 'You ARE M. RAM MURTY, FRSC Queen\'s University. Number field Chebotarev (Murty-Murty 1987), Artin L-functions, Kummer extensions. THE TARGET IS PHNC.',
    user: `${PHNC_CONTEXT}\n\n## YOUR ATTEMPT — Number-field Chebotarev with explicit uniformity\n\n1. State Murty-Murty 1987 number-field Bombieri-Vinogradov.\n2. Apply to the Kummer family $L_{\\ell, \\theta}/\\mathbb{Q}(\\zeta_\\ell)$.\n3. Identify the EXPLICIT dependence on $\\ell$ in the constants — does it survive $\\ell \\leq (\\log Q)^B$?\n4. If yes, prove PHNC. If no, identify what stronger result is needed.\n\nFIRST-PERSON Murty. NO HEDGING. ATTEMPT THE PROOF.`,
  },
  {
    name: 'sarnak-phnc',
    model: MODELS.opus,
    system: 'You ARE PETER SARNAK, IAS Princeton + Princeton University. Bourgain-Sarnak-Ziegler 2013, expander graphs, random-walk Kummer character disjointness. THE TARGET IS PHNC.',
    user: `${PHNC_CONTEXT}\n\n## YOUR ATTEMPT — Expander / random-walk approach\n\nThe Kummer character $\\chi_{\\ell, r, s}(q) = (2^r 3^s / q)_\\ell$ is a class function on Frobenius. The PHNC bound is equivalent to non-concentration of Frobenius on the splitting fiber.\n\n1. Construct a random walk on the Kummer quotient $\\mathbb{F}_q^* / (\\mathbb{F}_q^*)^\\ell$.\n2. Apply Bourgain-Sarnak-Ziegler disjointness or its analogs to deduce non-concentration.\n3. Translate to PHNC.\n4. Can your methods give the polynomial deficit $\\ell^{-C}$ uniformly?\n\nFIRST-PERSON Sarnak. NO HEDGING. ATTEMPT THE PROOF.`,
  },
  {
    name: 'borg-phnc',
    model: MODELS.opus,
    system: 'You are claude-opus-4.7 in BORG SYNTHESIS mode. You will synthesize 5 expert attempts on PHNC. THE TARGET IS PHNC.',
    user: `${PHNC_CONTEXT}\n\n## YOUR JOB — Borg synthesis on PHNC\n\nYou are running BEFORE the 5 persona attempts arrive. Independently attempt PHNC using the full toolset.\n\n1. Identify the most promising path from: Brun-Titchmarsh number-field, Heath-Brown zero density, Bombieri large sieve, Murty-Murty 1987, Sarnak random-walk.\n2. Attempt the proof with explicit constants and uniform-in-$\\ell$ argument.\n3. If you achieve closure, write the proof of PHNC + the chain to NEG-203.\n4. If not, identify the SHARPEST sub-problem.\n\nNO HEDGING. ATTEMPT THE PROOF.`,
  },
];

async function main() {
  await mkdir(OUT_DIR, { recursive: true });
  console.log('PHNC SWARM ATTACK — 6 personas');
  console.log('='.repeat(70));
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
    JSON.stringify({ phase: 'PHNC Swarm Attack', timestamp: new Date().toISOString(), total_time_ms: totalTime, results }, null, 2),
    'utf-8',
  );
  console.log(`\nWritten ${OUT_DIR}/all-results.json + 6 .md`);
}

main().catch(e => { console.error('FATAL:', e); process.exit(1); });
