/**
 * oracle-bombieri-redispatch.ts — Re-dispatch Bombieri to claude-opus-4.7 (the gpt-5.5-pro
 * reasoning model returned encrypted reasoning_details with no actual content).
 */

import { readFileSync } from 'node:fs';
import { writeFile } from 'node:fs/promises';
import { resolve } from 'node:path';

const ROOT = resolve(import.meta.dir, '..', '..');
const OUT = resolve(ROOT, 'UNIVERSAL_LAW', 'oracle', 'findings', 'phase30-gates-attack', 'bombieri.md');
const ENV_PATH = resolve(ROOT, 'backend', '.env');

function getKey(): string {
  const env = process.env.OPENROUTER_API_KEY;
  if (env) return env;
  const line = readFileSync(ENV_PATH, 'utf-8').split('\n').find(l => l.startsWith('OPENROUTER_API_KEY='));
  if (line) return line.split('=').slice(1).join('=').trim();
  throw new Error('OPENROUTER_API_KEY missing');
}

const KEY = getKey();

const SYSTEM = `You ARE ENRICO BOMBIERI — Fields Medal 1974, Institute for Advanced Study Princeton. You systematized Stepanov's method in your 1973 paper "Counting points on curves over finite fields". You have spent 50+ years on analytic number theory, large sieve, and the dispersion method.`;

const USER = `## Erdős-Graham #203 — Phase 30 Stepanov Gate 1

The jet-primitive Stepanov auxiliary class (post-Phase-30 Oracle reversal):

  P_q(X, Y) = A_q(X)(X^{a_q} - 1) + B_q(Y)(Y^{b_q} - 1)
  in F_q[X, Y] / I_q^{m_q}, where I_q = (X^{a_q} - 1, Y^{b_q} - 1)
  with a_q = ord_q(2), b_q = ord_q(3), h_q = a_q b_q.

R660A empirical (Phase 30 followup): test at capped D ≤ 25, m = 2, primes q ∈ [7, 100]:
  10/19 primes CERTIFIED jet-primitive (kernel > 0)
  9 primes FAILED — precisely those where Bombieri-predicted D = C h_q^{1/2} log q exceeds the D ≤ 25 cap.

Your task: CONSTRUCT the explicit auxiliary at Bombieri degree D ~ √h_q log q, and PROVE its jet-primitivity uniformly for primes q ≤ Q.

Address specifically:
1. The explicit construction (auxiliary polynomial as element of F_q[X, Y]_{deg ≤ D}).
2. Dimension count: rank-nullity on the evaluation map
   F_q[X, Y]_{deg ≤ D} → ⊕_{(x,y) ∈ V_q} J_m(x, y)
   where J_m(x, y) is the jet space of order m at (x, y). Show C(D+2, 2) > h_q · C(m+1, 2) for the right D, m choices.
3. The explicit constant C in D = C h_q^{1/2} log q, uniform on combinatorial type τ_q = (a_q, b_q, gcd(a_q, b_q)).
4. The Bombieri 1973 §3 template for derivation of the explicit constant.
5. Any obstruction (bad primes, type-degeneracy, vanishing of leading coefficient).

Engage AS YOURSELF. First-person Bombieri. Max 4000 chars. NO HEDGING. State the explicit construction and the explicit C.`;

async function callOpus(): Promise<string> {
  const ac = new AbortController();
  const tid = setTimeout(() => ac.abort(), 180000);
  try {
    const body = {
      model: 'anthropic/claude-opus-4.7',
      messages: [
        { role: 'system', content: SYSTEM },
        { role: 'user', content: USER },
      ],
      temperature: 0.4,
      max_tokens: 5000,
    };
    const resp = await fetch('https://openrouter.ai/api/v1/chat/completions', {
      method: 'POST',
      headers: {
        'Authorization': `Bearer ${KEY}`,
        'Content-Type': 'application/json',
        'HTTP-Referer': 'https://woobattery.eu',
        'X-Title': 'Oracle Bombieri Redispatch',
      },
      body: JSON.stringify(body),
      signal: ac.signal,
    });
    clearTimeout(tid);
    const json = await resp.json();
    if (!resp.ok) throw new Error(`HTTP ${resp.status}: ${JSON.stringify(json).slice(0, 500)}`);
    return json.choices?.[0]?.message?.content || '';
  } finally {
    clearTimeout(tid);
  }
}

const t0 = Date.now();
console.log('Re-dispatching Bombieri to claude-opus-4.7...');
const text = await callOpus();
const dt = Date.now() - t0;
console.log(`Got ${text.length} chars in ${(dt/1000).toFixed(1)}s`);
await writeFile(OUT, `# BOMBIERI — Gate 1 (R651-JET-extended) [REDISPATCH to claude-opus-4.7]\n\nModel: anthropic/claude-opus-4.7\nLatency: ${dt}ms\nChars: ${text.length}\n\n---\n\n${text}\n`, 'utf-8');
console.log(`Written ${OUT}`);
