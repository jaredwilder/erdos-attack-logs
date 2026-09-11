"""Bounded first campaign for the smallest unresolved S(4,5,21) frontier.

Runs a known SAT control and the order-3 cyclic reduction. A timeout is a
valid research result for this campaign; it is never promoted to UNSAT.
"""
import json
import os
import time
from pathlib import Path

from pysat.solvers import Cadical195

from steiner_exact_cover import (
    solve_pysat,
    solve_pysat_with_cyclic_automorphism,
    verify_design,
)

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "evidence" / "goldilocks_campaign.json"


def main() -> None:
    budget = float(os.environ.get("ORACLE_CAMPAIGN_BUDGET_S", "45"))
    started = time.time()
    result = {
        "campaign": "ORACLE-GOLDILOCKS-835-S4-5-21-CYCLIC-ORDER-3",
        "target": "Does a Steiner system S(4,5,21) exist?",
        "scope": "order-3 cyclic-invariant subcase only; UNSAT here does not disprove unrestricted existence",
        "budget_seconds_per_attack": budget,
        "runs": [],
    }

    control = solve_pysat(__import__("steiner_exact_cover").SteinerInstance(v=11, k=5, t=4), time_budget_s=min(15, budget), solver_cls=Cadical195, solver_name="pysat/cadical195-control")
    control_ok, control_msg = verify_design(11, 5, 4, control.blocks or []) if control.status == "SAT" else (False, "control did not produce a witness")
    result["runs"].append({"mode": "known_control_S4_5_11", "status": control.status, "wall_seconds": control.wall_seconds, "independent_verify_ok": control_ok, "independent_verify_msg": control_msg})

    target = solve_pysat_with_cyclic_automorphism(21, 5, 4, shift=7, time_budget_s=budget, solver_cls=Cadical195, solver_name="pysat/cadical195+cyclic-order-3")
    target_entry = {"mode": "target_cyclic_order_3", "status": target.status, "wall_seconds": target.wall_seconds, "num_vars": target.num_vars, "num_constraints": target.num_constraints, "note": target.note}
    if target.status == "SAT":
        ok, msg = verify_design(21, 5, 4, target.blocks or [])
        target_entry.update({"independent_verify_ok": ok, "independent_verify_msg": msg, "num_blocks_found": len(target.blocks or []), "blocks": [sorted(block) for block in target.blocks or []]})
    result["runs"].append(target_entry)
    result["elapsed_seconds"] = round(time.time() - started, 3)
    result["interpretation"] = "SAT plus independent verification is a real construction; UNSAT is limited to the order-3 cyclic subcase; TIMEOUT is inconclusive."
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
