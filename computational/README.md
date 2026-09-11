# computational/

Verification scripts, R753 computational spec, and AI handoff documents.

## Files

| File | Purpose |
|------|---------|
| `verify_finite_examples.py` | Verifies the finite examples in Paper 2 (CRT synchronization). |
| `compute_poisson_binomial_and_matroid.py` | Poisson-binomial concentration + matroid rank computation for Paper 10/11. |
| `verify_kummer_cut_gap_bounds.py` | Verifies Paper 9's cut-gap bounds. |
| `FINITE_EXAMPLE_VERIFICATION_FINAL.md` | Human-readable verification log. |
| `VERIFY_SCRIPT_OUTPUT_FINAL.txt` | Captured output from verification scripts. |
| `RANK3_KUMMER_SLOPE_COMPUTATION_SPEC.md` | R753 PARI/Python pseudocode for rank-3 Kummer slopes. |
| `PAPER2_RANK_R_PATCH.md` | R753 source patch text inserted into Paper 2. |
| `COMPANION_GAMMA_FIBER_PRIME_POWER_PATCH.md` | R753 source patch text inserted into the Companion note. |
| `AI_HANDOFF_R753_GOLD_STRENGTHENING.md` | R753 author's gold-strengthening packet handoff document. |

## How to verify

```bash
cd computational
python verify_finite_examples.py   # confirms finite congruence examples in Paper 2
python verify_kummer_cut_gap_bounds.py   # confirms cut-gap bounds in Paper 9
python compute_poisson_binomial_and_matroid.py   # Poisson-binomial computations
```

For LaTeX compile verification of all papers, see `../swarm/verify_all_papers.sh`.

## R753 patches

The R753 contribution (rank-$r$ generalization + prime-power Hensel lifting) was applied as patches:
- `PAPER2_RANK_R_PATCH.md` → Paper 2 (`../papers/02_crt_synchronization_projective_slopes.tex`)
- `COMPANION_GAMMA_FIBER_PRIME_POWER_PATCH.md` → Companion note (`../papers/companion_gamma_fiber_local_density.tex`)

Plus the full standalone Paper 6: `../papers/06_rank_r_synchronization_projective_kummer_geometry.tex`.
