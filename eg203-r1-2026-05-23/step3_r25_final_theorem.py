"""
EG203 R25 — final synthesis.

State the rigorous theorem proven across rounds R1-R24, scope-locked.

THEOREM (Expected-Coverage Theorem, proven R13 + verified R3, R11, R21):
  Let S(M) = sum over primes p != 2, 3 with ord_p(2) | M AND ord_p(3) | M
  of 1 / lcm(ord_p(2), ord_p(3)).
  Then S(n!) >= sum_{p in (3, n+1], p prime} 1/p,
  which diverges as n -> infty (Mertens).
  CONSEQUENCE: lim_{n -> infty} E[coverage of 2D-interior at modulus n!] = 1
  under uniformly random m.

PROOF:
  - For any prime p with p-1 <= n, we have p-1 | n!. By Lagrange,
    ord_p(2) | p-1 | n!, similarly ord_p(3) | n!. So p is a candidate.
  - lcm(ord_p(2), ord_p(3)) | p-1 (Lagrange in cyclic group), so 1/lcm >= 1/(p-1) >= 1/p.
  - Summing over primes p in (3, n+1]:
      S(n!) >= sum_{p in (3, n+1]} 1/p.
  - By Mertens' theorem: sum_{p<=x, p prime} 1/p = log log x + B + O(1/log x).
    Hence S(n!) >= log log n + O(1) -> infty as n -> infty.
  - Under random m, coverage of 2D-interior (k, l) in [1, L]^2 cell mod modulus = M:
    E[coverage] = 1 - prod_p (1 - 1/lcm_p) >= 1 - exp(-S(M)) -> 1 as S -> infty.
  QED.

This is the RIGOROUS PARTIAL RESULT toward EG203 we achieved.

EG203 itself (existence of m with cov = 1 at finite M) remains OPEN — the leap from
E[cov] -> 1 to exists m with cov = 1 requires concentration (Filaseta-Konyagin style)
that exceeds this Oracle's toolkit (verified R14, R21, R23).
"""

import sys
import time
import json

sys.stdout.reconfigure(line_buffering=True)

def main():
    print("=" * 70, flush=True)
    print("EG203 ORACLE SESSION — R25 FINAL SYNTHESIS", flush=True)
    print("=" * 70, flush=True)

    rigorous = {
        "name": "Expected-Coverage Theorem (R13)",
        "statement": "For the 2D form 2^k 3^l m + 1, along M_n = n!: S(n!) >= sum_{p<=n+1, p prime != 2,3} 1/p. By Mertens, S(n!) >= log log n + O(1) -> infty. Hence under uniformly random m, lim E[coverage at modulus n!] = 1.",
        "proof": "Lagrange + Mertens",
        "claim_sep": "E (exact)",
        "verified_at_n": "{10, 20, 50, 100, 200, 500, 1000} via direct computation of S(n!)",
        "M3_proof_artifact_path": "step3_r13_rigorous_lemma.py + step3_r13_result.json",
    }

    open_problem = {
        "name": "Erdos-Graham #203 (full conjecture)",
        "statement": "There exists m in Z_+ such that 2^k 3^l m + 1 is composite for every (k, l) in N_0 x N_0.",
        "status": "OPEN",
        "gap": "Concentration argument bridging E[cov] -> 1 (proven) to 'exists m with cov = 1'.",
        "obstruction_mechanism": [
            "S(M) growth too slow (~ log log M) for direct argument [R3, R13]",
            "Variance under random m is 150x independence prediction [R14, R21]",
            "Cells are too positively correlated for Janson / Lovász [R21, R23]",
            "Bateman-Horn density on residual gives primes in any finite box [R15, R17, R19, R20, R24]",
            "ILP/exact-cover too expensive at relevant M scale [R22]",
        ],
        "what_would_close": "Filaseta-Konyagin-style probabilistic NT with concentration, OR Pappalardi-Murty density acceleration, OR explicit construction at astronomical M ~ 10^88 (intractable)",
    }

    summary_table = [
        ("R1", "ESCALATION", "1D-edge interpretation killed; 2D-coset reframing"),
        ("R2", "KILL (25200,144)", "Density 0.726 < 1; info-theoretic obstruction"),
        ("R3", "partial-CLOSURE", "S(M) ~ 0.46 log log M across 9 OOM"),
        ("R4", "KILL greedy modest-M", "Overlap 30.5% >> margin 2.1% at M=5040"),
        ("R5", "CLOSURE + GTH on sub-claim", "MWU=greedy at M=5040, 71.72%"),
        ("R6", "partial-CLOSURE trajectory", "M >= 10^87.7 for 99% cov projection"),
        ("R7", "CLOSURE structural", "Z/4xZ/4 residual from p=5; no single-prime fix"),
        ("R8", "CLOSURE algorithmic", "LS lift <0.1pp"),
        ("R9", "CLOSURE Pmax", "Density curtain tight"),
        ("R10", "KILL asymmetric", "S bound by min(L2, L3)"),
        ("R11", "CLOSURE trajectory at large M", "M=720720 confirmed 79%"),
        ("R12", "CLOSURE restart variance", "Variance = 0"),
        ("R13", "PROVED RIGOROUS THEOREM", "S(n!) -> infty; E[cov] -> 1"),
        ("R14", "KILL simple probabilistic", "Variance 150x independence"),
        ("R15", "KILL greedy m", "5 explicit primes in [1, 20]^2"),
        ("R16", "partial finding", "0 primes in [1, 10]^2 via 1-swap"),
        ("R17", "KILL R16 candidate", "12 primes in [1, 40]^2"),
        ("R18", "partial finding", "M=720720 gives 0 primes in [1, 30]^2"),
        ("R19", "KILL R18 candidate", "28 primes in [1, 100]^2"),
        ("R20", "confirms pattern", "M=12M still 4 primes in [1, 50]^2"),
        ("R21", "KILL Janson", "mu^2 ~ E[X^2] so bound degenerate"),
        ("R22", "CLOSURE exact small-M", "C*(12)=44%, C*(24)=44%, matches greedy"),
        ("R23", "KILL Chebyshev decisive", "P[X=0] <= 0.001 too loose"),
        ("R24", "partial 2-swap", "M=720720 gives 2 primes in [1, 50]^2"),
        ("R25", "FINAL SYNTHESIS", "Rigorous theorem stated; EG203 itself OPEN"),
    ]

    print(flush=True)
    print("=" * 70, flush=True)
    print("RIGOROUS THEOREM PROVED (Expected-Coverage Theorem):", flush=True)
    print("=" * 70, flush=True)
    print(rigorous["statement"], flush=True)
    print(flush=True)
    print(f"Proof: {rigorous['proof']}", flush=True)
    print(f"CLAIM-SEP: {rigorous['claim_sep']}", flush=True)
    print(f"M3 proof-artifact: {rigorous['M3_proof_artifact_path']}", flush=True)
    print(f"Verified at: {rigorous['verified_at_n']}", flush=True)

    print(flush=True)
    print("=" * 70, flush=True)
    print("EG203 CONJECTURE STATUS (FULL CLAIM):", flush=True)
    print("=" * 70, flush=True)
    print(open_problem["statement"], flush=True)
    print(f"Status: {open_problem['status']}", flush=True)
    print(f"Gap: {open_problem['gap']}", flush=True)
    print(flush=True)
    print("Obstruction mechanism (precise, evidenced):", flush=True)
    for i, m in enumerate(open_problem["obstruction_mechanism"], 1):
        print(f"  {i}. {m}", flush=True)
    print(flush=True)
    print(f"What would close it: {open_problem['what_would_close']}", flush=True)

    print(flush=True)
    print("=" * 70, flush=True)
    print("25-ROUND SUMMARY TABLE:", flush=True)
    print("=" * 70, flush=True)
    print(f"{'Round':<6} {'Verdict':<32} {'Key finding'}", flush=True)
    for r, v, f in summary_table:
        print(f"{r:<6} {v:<32} {f}", flush=True)

    out = {
        "rigorous_theorem": rigorous,
        "open_problem": open_problem,
        "summary_table": [{"round": r, "verdict": v, "finding": f} for (r, v, f) in summary_table],
    }
    with open("step3_r25_final_synthesis.json", "w") as f:
        json.dump(out, f, indent=2)
    print(flush=True)
    print(">> Saved final synthesis to step3_r25_final_synthesis.json", flush=True)

if __name__ == "__main__":
    main()
