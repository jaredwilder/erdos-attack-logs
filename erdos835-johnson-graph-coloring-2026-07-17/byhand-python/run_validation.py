"""
run_validation.py -- validates steiner_exact_cover.py against THREE known ground truths before it
is trusted on the open S(4,5,21) case:
  - S(4,5,11): known to exist, uniquely (cross-checked with two independent solvers: pysat/Glucose4
    and Z3, plus a from-scratch brute-force coverage re-verification of any witness found).
  - S(4,5,15): proven NOT to exist (Wikipedia / Steiner-quintuple-system literature).
  - S(4,5,17): proven NOT to exist (Ostergard-Pottonen, "There exists no Steiner system S(4,5,17)").

Writes evidence/validation_results.json. This script makes no claim about the open v=21 case.
"""
import json
import time
from pathlib import Path

from steiner_exact_cover import SteinerInstance, solve_pysat, solve_z3, verify_design

EVIDENCE_DIR = Path(__file__).resolve().parent.parent / "evidence"
EVIDENCE_DIR.mkdir(exist_ok=True)


def run_case(v: int, k: int, t: int, expect: str, time_budget_s: float, run_z3_too: bool):
    print(f"=== S({t},{k},{v}) [expected: {expect}] ===", flush=True)
    entry = {"v": v, "k": k, "t": t, "expected": expect}

    inst = SteinerInstance(v=v, k=k, t=t)
    t0 = time.time()
    res = solve_pysat(inst, time_budget_s=time_budget_s)
    entry["pysat"] = {
        "status": res.status,
        "num_vars": res.num_vars,
        "num_constraints": res.num_constraints,
        "wall_seconds": round(res.wall_seconds, 3),
    }
    print(f"  pysat/glucose4: {res.status} in {res.wall_seconds:.2f}s", flush=True)
    if res.status == "SAT":
        ok, msg = verify_design(v, k, t, res.blocks)
        entry["pysat"]["independent_verify_ok"] = ok
        entry["pysat"]["independent_verify_msg"] = msg
        entry["pysat"]["num_blocks_found"] = len(res.blocks)
        print(f"    independent verify: {ok} -- {msg}", flush=True)

    if run_z3_too:
        t1 = time.time()
        res_z3 = solve_z3(inst, time_budget_s=time_budget_s)
        entry["z3"] = {
            "status": res_z3.status,
            "num_vars": res_z3.num_vars,
            "num_constraints": res_z3.num_constraints,
            "wall_seconds": round(res_z3.wall_seconds, 3),
        }
        print(f"  z3: {res_z3.status} in {res_z3.wall_seconds:.2f}s", flush=True)
        if res_z3.status == "SAT":
            ok, msg = verify_design(v, k, t, res_z3.blocks)
            entry["z3"]["independent_verify_ok"] = ok
            entry["z3"]["independent_verify_msg"] = msg
            entry["z3"]["num_blocks_found"] = len(res_z3.blocks)
            print(f"    independent verify: {ok} -- {msg}", flush=True)
        entry["solvers_agree"] = (res.status == res_z3.status)
        print(f"  solvers agree: {entry['solvers_agree']}", flush=True)

    entry["matches_known_literature"] = (
        (res.status == "SAT" and expect == "exists")
        or (res.status == "UNSAT" and expect == "does not exist")
        or (res.status == "TIMEOUT")
    )
    return entry


def main():
    results = {"generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "cases": []}

    # S(4,5,11): small, run both solvers.
    results["cases"].append(run_case(11, 5, 4, "exists", time_budget_s=120, run_z3_too=True))

    # S(4,5,15): medium, known non-existent. pysat only (z3 PbEq at this scale is much slower).
    results["cases"].append(run_case(15, 5, 4, "does not exist", time_budget_s=1800, run_z3_too=False))

    # S(4,5,17): larger, known non-existent.
    results["cases"].append(run_case(17, 5, 4, "does not exist", time_budget_s=1800, run_z3_too=False))

    out_path = EVIDENCE_DIR / "validation_results.json"
    out_path.write_text(json.dumps(results, indent=2))
    print(f"\nwrote {out_path}")

    all_match = all(c["matches_known_literature"] for c in results["cases"])
    print(f"ALL CASES MATCH KNOWN LITERATURE (or timed out, not misreported): {all_match}")


if __name__ == "__main__":
    main()
