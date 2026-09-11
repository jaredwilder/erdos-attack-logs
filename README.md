# erdos-attack-logs

**Attempt logs against a spread of Erdos problems, carrying the computations that landed and the
prior-art verdict that retired a lane.** Published complete, including the attempts that went
nowhere and the problem that was refuted.

Author: Jared Wilder. First public timestamp: 2026-09-10.

## The problems attacked

| directory | problem |
|---|---|
| `erdos345-power-completeness-threshold-2026-07-17` | #345, monotonicity of the anti-Waring threshold T(n^k) |
| `erdos835-johnson-graph-coloring-2026-07-17` | #835, Johnson graph coloring, touching existence of the Steiner system S(4,5,21) |
| `erdos950-fn-reciprocal-cluster-2026-07-15` | #950, prime reciprocal sums. **Refuted.** |
| `prime-gap-cramer-2026-05-23` | Cramer-type prime gap work, with a Lean directory |
| `bombieri-bvk` | Bombieri-Vinogradov / BVK dispatch |
| `phnc`, `eg203-r1-2026-05-23` | PHNC and EG203 round-one attacks |
| `research-findings/` | kummer-step4, phnc-swarm, phnc-largesieve-swarm |
| `computational/` | verification scripts, Poisson-binomial and matroid computation, finite-example checkers |
| `synthesis/` | the EG203 master synthesis, gold inventory, status map, and its own no-overclaim rules |

## What an attack log looks like here

The #345 dossier is representative and worth reading as the sample. It:

- names the source (Bloom's Erdos Problems page, Erdos-Graham 1980 p.55) and the underlying
  sequence (OEIS A001661, anti-Waring numbers), fetched live with the date;
- states plainly that the question is infinitary and **no finite computation can resolve it**,
  agreeing with the site's own `cannot be resolved by finite computation` tag;
- says what finite computation can honestly do instead: independently verify the known terms and
  report the empirical monotonicity record;
- lists the candidate problems surveyed and **rejected** before this one was chosen, and why;
- notes it was the sixth distinct problem attempted that day and deliberately picks a different
  mathematical flavor from the previous five.

That is the shape of every log in here. None of them closes anything.

## The refutation

Erdos #950 is recorded as **refuted** in the attempt log for that lane. It is published under its
own name rather than quietly dropped.

## Relationship to the rest

These are working logs, not results. The verified results are at
github.com/jaredwilder/erdos-theorems. The papers are at
github.com/jaredwilder/eg203-kummer-papers. The record of a claim this program had to withdraw is
at github.com/jaredwilder/erdos411-retraction-record.

## License

Apache-2.0.
