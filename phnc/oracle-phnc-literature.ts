/**
 * oracle-phnc-literature.ts — Perplexity sonar-pro literature search for PHNC theorem.
 *
 * Find known unconditional Chebotarev-Brun-Titchmarsh / zero-density estimates
 * for fixed-radical Kummer extensions $\mathbb{Q}(\zeta_\ell, \theta^{1/\ell})/\mathbb{Q}(\zeta_\ell)$
 * uniformly in $\ell$.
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
const SONAR = 'perplexity/sonar-pro';

const QUERIES = [
  {
    name: 'phnc-cheb-brun-titchmarsh',
    query: 'Chebotarev Brun-Titchmarsh theorem fixed-radical Kummer extensions Q(zeta_ell, theta^{1/ell}) uniform in ell degree polylogarithmic. Latest unconditional results 2020-2026, particularly for relative cyclic extensions of degree ell over cyclotomic base, with explicit constants polynomial in ell.',
  },
  {
    name: 'phnc-hecke-zero-density',
    query: 'Zero density estimate Hecke L-function cyclotomic field Q(zeta_ell) uniform in ell polylogarithmic, log-free Thorner-Zaman 2017 2019 effective Chebotarev, Heath-Brown 1992 zero density extended to Hecke characters on number fields.',
  },
  {
    name: 'phnc-power-residue-deficit',
    query: 'Polynomial deficit ell-th power residue density primes p congruent 1 mod ell theta = 2^r 3^s not perfect ell-th power. Density 1 - ell^{-C} uniform in ell. Kummer splitting Chebotarev density theorem with explicit polynomial-in-ell constants.',
  },
  {
    name: 'phnc-multiplicatively-independent',
    query: 'Multiplicatively independent integers 2 3 ell-th power residues primes uniform splitting Kummer extension Q(zeta_ell, 2^{1/ell}, 3^{1/ell}) density theorem polylogarithmic ell. Pappalardi 1996, Lenstra Artin conjecture, recent results 2020-2026.',
  },
];

async function callSonar(query: string, timeoutMs = 120000): Promise<{ text: string; latency: number; error?: string }> {
  const t0 = Date.now();
  const ac = new AbortController();
  const tid = setTimeout(() => ac.abort(), timeoutMs);
  try {
    const body = {
      model: SONAR,
      messages: [
        { role: 'system', content: 'You are a literature survey expert in analytic number theory. Provide citation-heavy, paper-specific answers. List specific theorems and their precise statements when known.' },
        { role: 'user', content: query },
      ],
      temperature: 0.2,
      max_tokens: 4000,
    };
    const resp = await fetch('https://openrouter.ai/api/v1/chat/completions', {
      method: 'POST',
      headers: {
        'Authorization': `Bearer ${KEY}`,
        'Content-Type': 'application/json',
        'HTTP-Referer': 'https://woobattery.eu',
        'X-Title': 'PHNC Literature',
      },
      body: JSON.stringify(body),
      signal: ac.signal,
    });
    clearTimeout(tid);
    const json = await resp.json();
    const latency = Date.now() - t0;
    if (!resp.ok) return { text: '', latency, error: `HTTP ${resp.status}` };
    return { text: json.choices?.[0]?.message?.content || '', latency };
  } catch (e: any) {
    clearTimeout(tid);
    return { text: '', latency: Date.now() - t0, error: e?.message || String(e) };
  }
}

async function main() {
  await mkdir(OUT_DIR, { recursive: true });
  console.log('PHNC literature search via perplexity sonar-pro');
  console.log('='.repeat(70));
  console.log();
  const t0 = Date.now();
  const promises = QUERIES.map(async (q) => {
    const { text, latency, error } = await callSonar(q.query);
    const fp = resolve(OUT_DIR, `${q.name}.md`);
    await writeFile(fp, `# ${q.name.toUpperCase()}\n\nModel: ${SONAR}\nLatency: ${latency}ms\nQuery: ${q.query}\n\n---\n\n${text}${error ? `\n\n## ERROR\n${error}` : ''}`, 'utf-8');
    console.log(`✓ ${q.name.padEnd(35)} (${(latency/1000).toFixed(1)}s, ${text.length} chars)`);
    return { name: q.name, latency, chars: text.length, error };
  });
  const results = await Promise.all(promises);
  console.log(`\nTotal: ${((Date.now()-t0)/1000).toFixed(1)}s`);
  await writeFile(resolve(OUT_DIR, 'literature-results.json'), JSON.stringify({ results }, null, 2), 'utf-8');
}

main().catch(e => { console.error('FATAL:', e); process.exit(1); });
