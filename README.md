# erdos-attack-logs

**Attempt logs across a spread of Erdős problems, preserving both the research provenance and the mathematical outputs that survived:** computations, refutations, finite verifications, route eliminations, and prior-art verdicts.

Author: Jared Wilder. First public timestamp: 2026-09-10.

## The problems attacked

| directory | problem / content |
|---|---|
| `erdos345-power-completeness-threshold-2026-07-17` | #345, monotonicity of the anti-Waring threshold `T(n^k)`; known finite terms independently reproduced and the computational boundary stated. |
| `erdos835-johnson-graph-coloring-2026-07-17` | #835, Johnson graph colouring and the Steiner-system route. |
| `erdos950-fn-reciprocal-cluster-2026-07-15` | #950, prime reciprocal sums; the tested growth mechanism is **refuted by its own data**. |
| `prime-gap-cramer-2026-05-23` | Cramér-type prime-gap work with a Lean directory. |
| `bombieri-bvk` | Bombieri–Vinogradov / BVK dispatch material. |
| `phnc`, `eg203-r1-2026-05-23` | PHNC and EG203 round-one attacks. |
| `research-findings/` | Kummer step-4, PHNC swarm, and PHNC large-sieve swarm outputs. |
| `computational/` | Verification scripts, Poisson-binomial and matroid computation, finite-example checkers. |
| `synthesis/` | EG203 master synthesis, gold inventory, status map, and claim-discipline files. |

## What an attack log records

The #345 dossier is representative. It:

- freezes the source problem and underlying sequence (OEIS A001661 / anti-Waring numbers);
- identifies which part of the question is infinitary and which finite terms can be checked exactly;
- independently reproduces the known finite terms and records the empirical monotonicity range;
- records alternative targets surveyed before the lane was chosen and why they were rejected;
- preserves the route-selection and stopping logic alongside the computation.

That is the role of this repository: not merely a transcript dump, but a provenance layer tying each mathematical output to the question, route, computation, and stopping condition that produced it.

## Refutations and prior-art outcomes are mathematical outputs too

The Erdős #950 lane records a genuine refutation of the tested growth mechanism, with the oscillation band and near-zero `R^2` preserved rather than deleted after the route died.

Other lanes terminate because a literature result already occupies the intended theorem. Those prior-art verdicts are kept beside the attempted derivation so a rediscovery cannot later be promoted as new work.

## Relationship to the rest of the release

When an output becomes substantial enough to stand alone, it is extracted into a focused repository: kernel-verified theorem work in `erdos-theorems`, the Kummer/EG203 papers in `eg203-kummer-papers`, exact search frontiers in `erdos-computational-searches`, and correction/retraction records in their dedicated repositories.

This repository keeps the attack-level provenance that those polished subject homes intentionally omit.

## License

Apache-2.0.
