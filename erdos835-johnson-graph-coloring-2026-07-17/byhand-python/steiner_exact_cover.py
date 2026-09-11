"""
steiner_exact_cover.py

Real, from-scratch exact-cover / SAT solver for Steiner system S(t, k, v) existence,
built for Erdos Problem #835 (erdosproblems.com/835). This file is a LIBRARY -- it makes
no claims by itself. See run_validation.py and run_s4_5_21.py for the actual runs and
their honestly-reported outputs (evidence/*.json).

Formulation (exact cover, valid whenever k = t + 1, which is the S(4,5,v) case we need):
  - One boolean variable per k-subset ("block") of {0, ..., v-1}.
  - For every t-subset T, exactly one of the (v - t) blocks T union {x} (x not in T) must be chosen.
    This is the Steiner condition: every t-subset covered by exactly one block.
  - "exactly one of m literals" is encoded with pysat's CardEnc (a real, tested cardinality-constraint
    encoder), not a hand-rolled encoding.

Two independent solving paths are provided (Z3 and a pysat CDCL SAT backend) so a
positive (SAT) result on the validation cases can be cross-checked by a second, independently
implemented solver before we trust the same code path on the open v=21 case.

A brute-force `verify_design` function independently re-checks any claimed solution
(recomputes every t-subset's coverage count from the raw block list) so a SAT witness is
never accepted on the solver's say-so alone.
"""
from __future__ import annotations

import itertools
import time
from dataclasses import dataclass, field
from typing import Optional

from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
from pysat.solvers import Glucose4, Kissat404


@dataclass
class SteinerInstance:
    v: int
    k: int
    t: int
    # optional: only build variables for blocks within these orbit representatives
    # (used for prescribed-automorphism-group search). If None, all C(v,k) blocks are variables.
    block_universe: Optional[list[frozenset]] = None

    def __post_init__(self) -> None:
        if self.k != self.t + 1:
            raise ValueError("this exact-cover formulation requires k == t + 1")


@dataclass
class SolveResult:
    status: str  # "SAT", "UNSAT", "TIMEOUT"
    blocks: Optional[list[frozenset]] = None
    num_vars: int = 0
    num_constraints: int = 0
    wall_seconds: float = 0.0
    solver: str = ""
    note: str = ""


def all_k_subsets(v: int, k: int) -> list[frozenset]:
    return [frozenset(c) for c in itertools.combinations(range(v), k)]


def all_t_subsets(v: int, t: int) -> list[frozenset]:
    return [frozenset(c) for c in itertools.combinations(range(v), t)]


def extending_blocks(t_subset: frozenset, v: int) -> list[frozenset]:
    """All k=t+1 blocks that contain this t-subset (append exactly one more point)."""
    return [t_subset | {x} for x in range(v) if x not in t_subset]


def build_cnf(inst: SteinerInstance):
    """Builds the exact-cover CNF. Returns (cnf, var_of_block, block_of_var, pool)."""
    from pysat.formula import CNF

    if inst.block_universe is not None:
        blocks = inst.block_universe
    else:
        blocks = all_k_subsets(inst.v, inst.k)

    pool = IDPool()
    var_of_block: dict[frozenset, int] = {}
    for b in blocks:
        var_of_block[b] = pool.id(("block", b))
    block_of_var = {vid: b for b, vid in var_of_block.items()}
    block_set = set(blocks)

    cnf = CNF()
    num_constraints = 0
    for T in all_t_subsets(inst.v, inst.t):
        cand = [b for b in extending_blocks(T, inst.v) if b in block_set]
        if not cand:
            # This t-subset has no candidate extending block in the (restricted) universe:
            # the restricted instance is trivially UNSAT. Encode as a hard empty-domain contradiction.
            cnf.append([1])
            cnf.append([-1])
            num_constraints += 1
            continue
        lits = [var_of_block[b] for b in cand]
        enc = CardEnc.equals(lits=lits, bound=1, top_id=pool.top, encoding=EncType.seqcounter)
        cnf.extend(enc.clauses)
        pool.top = max(pool.top, cnf.nv)
        num_constraints += 1

    return cnf, var_of_block, block_of_var, pool


def verify_design(v: int, k: int, t: int, blocks: list[frozenset]) -> tuple[bool, str]:
    """Independent brute-force check: does `blocks` cover every t-subset of {0..v-1} EXACTLY once?
    This re-derives coverage from scratch -- it does not trust the solver's internal state."""
    coverage: dict[frozenset, int] = {}
    for b in blocks:
        if len(b) != k:
            return False, f"block {sorted(b)} has size {len(b)}, expected {k}"
        for T in itertools.combinations(sorted(b), t):
            fT = frozenset(T)
            coverage[fT] = coverage.get(fT, 0) + 1
    all_t = all_t_subsets(v, t)
    if len(coverage) != len(all_t):
        return False, f"covered {len(coverage)} distinct t-subsets, expected {len(all_t)}"
    bad = [T for T in all_t if coverage.get(T, 0) != 1]
    if bad:
        sample = sorted(bad[0])
        cnt = coverage.get(bad[0], 0)
        return False, f"{len(bad)} t-subsets miscovered, e.g. {sample} covered {cnt} times (want 1)"
    return True, "every t-subset covered exactly once"


def _solve_glucose_with_timeout(solver: Glucose4, time_budget_s: float) -> Optional[bool]:
    """Runs solver.solve_limited() with a real wall-clock cutoff enforced via solver.interrupt()
    fired from a background timer thread -- pysat's Glucose4 has no timeout parameter on solve()
    itself, so without this a hard/UNSAT instance can run unboundedly. Returns True (SAT),
    False (UNSAT), or None (interrupted -- budget exhausted, status unknown)."""
    import threading

    timer = threading.Timer(time_budget_s, solver.interrupt)
    timer.daemon = True
    timer.start()
    try:
        result = solver.solve_limited(expect_interrupt=True)
    finally:
        timer.cancel()
    return result


def solve_pysat(
    inst: SteinerInstance, time_budget_s: float = 300.0, solver_cls=Glucose4, solver_name: str = "pysat/glucose4"
) -> SolveResult:
    t0 = time.time()
    cnf, var_of_block, block_of_var, pool = build_cnf(inst)
    build_time = time.time() - t0
    with solver_cls(bootstrap_with=cnf.clauses, use_timer=True) as solver:
        t1 = time.time()
        sat = _solve_glucose_with_timeout(solver, time_budget_s)
        solve_time = time.time() - t1
        if sat is None:
            return SolveResult(
                status="TIMEOUT",
                num_vars=cnf.nv,
                num_constraints=len(all_t_subsets(inst.v, inst.t)),
                wall_seconds=build_time + solve_time,
                solver=solver_name,
                note=f"interrupted after {time_budget_s}s wall-clock budget; status unknown",
            )
        if not sat:
            return SolveResult(
                status="UNSAT",
                num_vars=cnf.nv,
                num_constraints=len(all_t_subsets(inst.v, inst.t)),
                wall_seconds=build_time + solve_time,
                solver=solver_name,
            )
        model = solver.get_model()
        true_vars = {lit for lit in model if lit > 0}
        chosen = [b for b, vid in var_of_block.items() if vid in true_vars]
        return SolveResult(
            status="SAT",
            blocks=chosen,
            num_vars=cnf.nv,
            num_constraints=len(all_t_subsets(inst.v, inst.t)),
            wall_seconds=build_time + solve_time,
            solver=solver_name,
        )


def solve_z3(inst: SteinerInstance, time_budget_s: float = 300.0) -> SolveResult:
    import z3

    t0 = time.time()
    if inst.block_universe is not None:
        blocks = inst.block_universe
    else:
        blocks = all_k_subsets(inst.v, inst.k)
    block_set = set(blocks)
    x = {b: z3.Bool(f"b_{'_'.join(map(str, sorted(b)))}") for b in blocks}

    s = z3.Solver()
    s.set("timeout", int(time_budget_s * 1000))
    n_constraints = 0
    for T in all_t_subsets(inst.v, inst.t):
        cand = [b for b in extending_blocks(T, inst.v) if b in block_set]
        if not cand:
            s.add(z3.BoolVal(False))
            n_constraints += 1
            continue
        lits = [x[b] for b in cand]
        s.add(z3.PbEq([(lit, 1) for lit in lits], 1))
        n_constraints += 1

    t1 = time.time()
    res = s.check()
    solve_time = time.time() - t1
    build_time = t1 - t0

    if res == z3.unsat:
        return SolveResult(
            status="UNSAT",
            num_vars=len(blocks),
            num_constraints=n_constraints,
            wall_seconds=build_time + solve_time,
            solver="z3",
        )
    if res == z3.unknown:
        return SolveResult(
            status="TIMEOUT",
            num_vars=len(blocks),
            num_constraints=n_constraints,
            wall_seconds=build_time + solve_time,
            solver="z3",
            note=f"z3 returned unknown after {time_budget_s}s timeout",
        )
    m = s.model()
    chosen = [b for b in blocks if z3.is_true(m.eval(x[b], model_completion=True))]
    return SolveResult(
        status="SAT",
        blocks=chosen,
        num_vars=len(blocks),
        num_constraints=n_constraints,
        wall_seconds=build_time + solve_time,
        solver="z3",
    )


def solve_pysat_with_cyclic_automorphism(
    v: int,
    k: int,
    t: int,
    shift: int,
    time_budget_s: float = 300.0,
    solver_cls=Glucose4,
    solver_name: str = "pysat/glucose4+cyclic-automorphism",
) -> SolveResult:
    """Same exact-cover CNF as solve_pysat (full, unrestricted variable set -- proven-correct
    encoding), plus equivalence clauses forcing invariance under x -> x+shift (mod v). This is a
    real additional constraint (never a relaxation), so a SAT result here is a genuine solution to
    the *unrestricted* problem too (verify_design re-checks it with no knowledge of the group), and
    an UNSAT result here only proves non-existence *within this specific automorphism*, which is
    reported as such -- never rounded up to general non-existence."""
    t0 = time.time()
    inst = SteinerInstance(v=v, k=k, t=t)
    cnf, var_of_block, block_of_var, pool = build_cnf(inst)
    pairs = add_cyclic_automorphism_constraints(cnf, var_of_block, v, k, shift)
    build_time = time.time() - t0
    with solver_cls(bootstrap_with=cnf.clauses, use_timer=True) as solver:
        t1 = time.time()
        sat = _solve_glucose_with_timeout(solver, time_budget_s)
        solve_time = time.time() - t1
        if sat is None:
            return SolveResult(
                status="TIMEOUT",
                num_vars=cnf.nv,
                num_constraints=len(all_t_subsets(v, t)),
                wall_seconds=build_time + solve_time,
                solver=solver_name,
                note=f"interrupted after {time_budget_s}s wall-clock budget; status unknown "
                f"(restricted to x->x+{shift} mod {v} invariance; {pairs} orbit-equivalence pairs)",
            )
        if not sat:
            return SolveResult(
                status="UNSAT",
                num_vars=cnf.nv,
                num_constraints=len(all_t_subsets(v, t)),
                wall_seconds=build_time + solve_time,
                solver=solver_name,
                note=f"UNSAT restricted to designs invariant under x->x+{shift} (mod {v}); "
                f"{pairs} orbit-equivalence pairs enforced. Does NOT prove general non-existence.",
            )
        model = solver.get_model()
        true_vars = {lit for lit in model if lit > 0}
        chosen = [b for b, vid in var_of_block.items() if vid in true_vars]
        return SolveResult(
            status="SAT",
            blocks=chosen,
            num_vars=cnf.nv,
            num_constraints=len(all_t_subsets(v, t)),
            wall_seconds=build_time + solve_time,
            solver=solver_name,
            note=f"invariant under x->x+{shift} (mod {v})",
        )


def cyclic_orbits(v: int, k: int, shift: int) -> list[list[frozenset]]:
    """Partitions all k-subsets of Z_v into orbits of the cyclic group <x -> x+shift mod v>."""
    seen: set[frozenset] = set()
    orbits: list[list[frozenset]] = []
    for c in itertools.combinations(range(v), k):
        b = frozenset(c)
        if b in seen:
            continue
        orb = []
        cur = b
        for _ in range(v):
            orb.append(cur)
            cur = frozenset((x + shift) % v for x in cur)
            if cur == b:
                break
        seen |= set(orb)
        orbits.append(orb)
    return orbits


def add_cyclic_automorphism_constraints(cnf, var_of_block: dict, v: int, k: int, shift: int) -> int:
    """Adds equivalence clauses x_b <-> x_{shift(b)} for every block b, forcing any solution to
    the (unrestricted, already-correct) exact-cover CNF to additionally be invariant under the
    cyclic map x -> x+shift (mod v). This deliberately does NOT reduce the variable set or
    reconstruct the per-constraint literal lists by hand (which has a multiplicity trap: a single
    t-subset can have two of its extending blocks in the same orbit, and collapsing to one
    representative variable there would silently double-count coverage). Instead it just adds
    constraints on top of the base formula, so build_cnf's already-validated exact-cover semantics
    are untouched and verify_design remains the independent ground-truth check regardless of how
    a witness was found. Returns the number of equivalence clause-pairs added."""
    pairs_added = 0
    handled: set[frozenset] = set()
    for b, vid in list(var_of_block.items()):
        if b in handled:
            continue
        shifted = frozenset((x + shift) % v for x in b)
        if shifted == b:
            handled.add(b)
            continue
        if shifted not in var_of_block:
            continue
        vid2 = var_of_block[shifted]
        cnf.append([-vid, vid2])
        cnf.append([vid, -vid2])
        pairs_added += 1
        handled.add(b)
    return pairs_added
