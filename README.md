# Erdős research logs

Research records across a range of Erdős problems, preserving both provenance and the mathematical outputs that survived: computations, refutations, finite verifications, eliminated approaches, and prior-art findings.

The repository retains its historical name, `erdos-attack-logs`, but the contents are ordinary mathematical research logs rather than a separate class of result.

Author: Jared Wilder. First public timestamp: 2026-09-10.

## Problems and directories

| directory | problem / content |
|---|---|
| `erdos345-power-completeness-threshold-2026-07-17` | #345, monotonicity of the anti-Waring threshold `T(n^k)`; known finite terms independently reproduced and the computational boundary stated. |
| `erdos835-johnson-graph-coloring-2026-07-17` | #835, Johnson graph colouring and the Steiner-system approach. |
| `erdos950-fn-reciprocal-cluster-2026-07-15` | #950, prime reciprocal sums; the tested growth mechanism is **refuted by its own data**. |
| `prime-gap-cramer-2026-05-23` | Cramér-type prime-gap work with a Lean directory. |
| `bombieri-bvk` | Bombieri–Vinogradov / BVK notes and computations. |
| `phnc`, `eg203-r1-2026-05-23` | PHNC and early EG203 work. |
| `research-findings/` | Kummer step-4, PHNC, and large-sieve research outputs. |
| `computational/` | Verification scripts, Poisson-binomial and matroid computations, finite-example checkers. |
| `synthesis/` | EG203 synthesis, result inventory, status map, and evidence notes. |

## What a research log records

The #345 dossier is representative. It:

- freezes the source problem and underlying sequence (OEIS A001661 / anti-Waring numbers);
- separates the infinitary question from finite terms that can be checked exactly;
- independently reproduces known finite terms and records the observed monotonicity range;
- records alternative mathematical approaches considered and why they were abandoned;
- preserves the stopping condition alongside the computation.

That provenance matters when a later theorem or computation is extracted into a cleaner subject repository: a reader can still recover how the result arose and what alternatives were tested.

## Refutations and prior art

The Erdős #950 record contains a genuine refutation of the tested growth mechanism, with the oscillation band and near-zero `R^2` retained as the mathematical evidence.

Other projects stop because the intended theorem was already present in the literature. Those prior-art findings remain attached to the attempted derivations so rediscoveries are not later mistaken for new results.

## Relationship to the rest of the release

Substantial results are extracted into focused repositories: kernel-verified theorem work in `erdos-theorems`, Kummer/EG203 papers in `eg203-kummer-papers`, exact search frontiers in `erdos-computational-searches`, and corrections/retractions in dedicated historical records.

This repository keeps the research provenance that those subject-focused repositories intentionally omit.

## License

Apache-2.0.