"""
run_s4_5_21.py -- the actual open-problem attempt. Existence of S(4,5,21) is a real, ~15-year-old
open question in design theory (Wikipedia: "the smallest order for which the existence is not
known (as of 2011) is 21"; Kolotoglu 2014, JCD, narrows a hypothetical full automorphism group to
order in {1,2,3,4,5,6,7,10} but does not resolve existence). This script does NOT claim to
resolve it. It runs the SAME solver validated in run_validation.py (three ground-truth matches)
against v=21, inside disclosed time budgets, both:
  (a) unrestricted (the real open question, almost certainly too large to finish here -- reported
      honestly as SAT / UNSAT / TIMEOUT, whatever actually happens), and
  (b) restricted to be invariant under a small cyclic automorphism (orders 3 and 7, both inside
      Kolotoglu's allowed set and both natural divisors of 21) -- a standard design-theory search
      reduction. A SAT result here would be a real construction (independently re-verified). An
      UNSAT result here only rules out THAT specific automorphism, not general existence, and is
      reported as such.

Writes evidence/s4_5_21_results.json.
"""
import json
import os
import time
from pathlib import Path

from pysat.solvers import Cadical195

from steiner_exact_cover import (
    SteinerInstance,
    solve_pysat,
    solve_pysat_with_cyclic_automorphism,
    verify_design,
)

EVIDENCE_DIR = Path(__file__).resolve().parent.parent / "evidence"
EVIDENCE_DIR.mkdir(exist_ok=True)


def main():
    budget = float(os.environ.get("ORACLE_CAMPAIGN_BUDGET_S", "1800"))
    results = {"generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "runs": []}

    # (a) unrestricted -- the real open question.
    print("=== S(4,5,21) UNRESTRICTED ===", flush=True)
    inst = SteinerInstance(v=21, k=5, t=4)
    t0 = time.time()
    res = solve_pysat(inst, time_budget_s=budget, solver_cls=Cadical195, solver_name="pysat/cadical195")
    entry = {
        "mode": "unrestricted",
        "status": res.status,
        "num_vars": res.num_vars,
        "num_constraints": res.num_constraints,
        "wall_seconds": round(res.wall_seconds, 3),
    }
    print(f"  status: {res.status} in {res.wall_seconds:.1f}s", flush=True)
    if res.status == "SAT":
        ok, msg = verify_design(21, 5, 4, res.blocks)
        entry["independent_verify_ok"] = ok
        entry["independent_verify_msg"] = msg
        entry["num_blocks_found"] = len(res.blocks)
        entry["blocks"] = [sorted(b) for b in res.blocks]
        print(f"  independent verify: {ok} -- {msg}", flush=True)
        if ok:
            print("  *** REAL S(4,5,21) FOUND AND INDEPENDENTLY VERIFIED ***", flush=True)
    results["runs"].append(entry)

    # (b) restricted to cyclic automorphisms of order 3 and 7 (both allowed per Kolotoglu 2014,
    # both natural divisors of 21).
    for shift, order in [(7, 3), (3, 7)]:
        print(f"=== S(4,5,21) invariant under x->x+{shift} (mod 21), order {order} ===", flush=True)
        t1 = time.time()
        res2 = solve_pysat_with_cyclic_automorphism(
            21, 5, 4, shift=shift, time_budget_s=budget,
            solver_cls=Cadical195, solver_name="pysat/cadical195+cyclic-automorphism",
        )
        entry2 = {
            "mode": f"cyclic_order_{order}_shift_{shift}",
            "status": res2.status,
            "num_vars": res2.num_vars,
            "num_constraints": res2.num_constraints,
            "wall_seconds": round(res2.wall_seconds, 3),
            "note": res2.note,
        }
        print(f"  status: {res2.status} in {res2.wall_seconds:.1f}s -- {res2.note}", flush=True)
        if res2.status == "SAT":
            ok, msg = verify_design(21, 5, 4, res2.blocks)
            entry2["independent_verify_ok"] = ok
            entry2["independent_verify_msg"] = msg
            entry2["num_blocks_found"] = len(res2.blocks)
            entry2["blocks"] = [sorted(b) for b in res2.blocks]
            print(f"  independent verify: {ok} -- {msg}", flush=True)
            if ok:
                print(f"  *** REAL S(4,5,21) FOUND (order-{order} invariant) AND INDEPENDENTLY VERIFIED ***", flush=True)
        results["runs"].append(entry2)

        out_path = EVIDENCE_DIR / "s4_5_21_results.json"
        out_path.write_text(json.dumps(results, indent=2))
        print(f"  (checkpoint written to {out_path})", flush=True)

    out_path = EVIDENCE_DIR / "s4_5_21_results.json"
    out_path.write_text(json.dumps(results, indent=2))
    print(f"\nwrote {out_path}")


if __name__ == "__main__":
    main()
