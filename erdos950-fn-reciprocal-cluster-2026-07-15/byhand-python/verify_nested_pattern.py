"""
Independent verification of a structural pattern noticed in the ALREADY-COMPUTED Z3 dense-sweep
results (evidence/z3_dense_sweep_results.json, produced 2026-07-15 by z3_dense_sweep.py -- NOT
re-run here, only re-read and re-derived from). This script makes NO new solver calls -- it is a
pure arithmetic cross-check of the existing evidence file, to confirm or refute an observation
before spending any new compute chasing it.

Observation to test: for each k in {6,8,...,20}, take the Z3-CERTIFIED optimal tuple's "gap from
top" multiset G(k) = sorted({W - b : b in pattern, b != W}) (this is exactly the set of reciprocal-
sum denominators). Does G(k) subset G(k+2), with the two new elements always larger than every
element already in G(k)? If true for all 7 consecutive pairs, this is a real (if still unexplained)
structural fact about the independently-computed optima -- each (k, W) instance was optimized by a
FRESH Z3 call with no shared state, so any such nesting is an emergent property of the extremal
tuples themselves, not an artifact of the solver's search order.
"""
import json

def gap_set(entry):
    pattern = entry["best_pattern"]
    W = entry["best_W"]
    return sorted(W - b for b in pattern[:-1])

def main():
    with open("../evidence/z3_dense_sweep_results.json") as fh:
        data = json.load(fh)
    ks = sorted(int(k) for k in data.keys())
    print(f"k values present: {ks}")
    prev_k = None
    prev_g = None
    all_nested = True
    for k in ks:
        g = gap_set(data[str(k)])
        assert len(g) == k - 1, f"k={k}: expected {k-1} gaps, got {len(g)}"
        # cross-check: sum(1/g) must match reported best_S to float precision

        S_recomputed = sum(1.0 / x for x in g)
        S_reported = data[str(k)]["best_S"]
        assert abs(S_recomputed - S_reported) < 1e-9, f"k={k}: S mismatch {S_recomputed} vs {S_reported}"
        if prev_g is not None:
            is_subset = set(prev_g).issubset(set(g))
            new_elems = sorted(set(g) - set(prev_g))
            all_new_are_larger = all(x > max(prev_g) for x in new_elems) if new_elems else False
            print(f"k={prev_k:2d}->  {k:2d}: G({prev_k}) subset of G({k})? {is_subset}   "
                  f"new elements added: {new_elems}   all-larger-than-old-max: {all_new_are_larger}")
            if not (is_subset and all_new_are_larger):
                all_nested = False
        prev_k, prev_g = k, g
    print()
    print(f"S(k) values (re-derived independently from raw patterns, not copied from the dossier):")
    for k in ks:
        g = gap_set(data[str(k)])
        print(f"  k={k:2d}  S={sum(1.0/x for x in g):.6f}  gaps={g}")
    print()
    print(f"VERDICT: full nested-nesting-with-strictly-larger-new-elements holds across all {len(ks)-1} "
          f"consecutive pairs = {all_nested}")

if __name__ == "__main__":
    main()
