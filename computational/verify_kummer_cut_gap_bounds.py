"""Exact binary verifier for Papers 8 and 9.

Checks, over small deterministic examples:
1. Direct Bernoulli convolution on F_2^r equals the Paper 8 Fourier formula.
2. The Paper 9 crude and refined cut-gap bounds hold.

The script uses rational arithmetic only.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import product
from typing import Dict, Iterable, List, Sequence, Tuple

Vector = Tuple[int, ...]


def dot(a: Vector, b: Vector) -> int:
    return sum(x * y for x, y in zip(a, b)) % 2


def xor(a: Vector, b: Vector) -> Vector:
    return tuple((x + y) % 2 for x, y in zip(a, b))


def vectors(r: int) -> List[Vector]:
    return [tuple(bits) for bits in product([0, 1], repeat=r)]


def nonzero_vectors(r: int) -> List[Vector]:
    return [v for v in vectors(r) if any(v)]


def direct_distribution(rows: Sequence[Vector], probs: Sequence[Fraction], r: int) -> Dict[Vector, Fraction]:
    zero = tuple(0 for _ in range(r))
    dist: Dict[Vector, Fraction] = {zero: Fraction(1)}
    for row, p in zip(rows, probs):
        nxt: Dict[Vector, Fraction] = {}
        for state, mass in dist.items():
            nxt[state] = nxt.get(state, Fraction(0)) + mass * (1 - p)
            shifted = xor(state, row)
            nxt[shifted] = nxt.get(shifted, Fraction(0)) + mass * p
        dist = nxt
    return {v: dist.get(v, Fraction(0)) for v in vectors(r)}


def normalized_collision_direct(rows: Sequence[Vector], probs: Sequence[Fraction], r: int) -> Fraction:
    dist = direct_distribution(rows, probs, r)
    uniform = Fraction(1, 2**r)
    return sum((mass - uniform) ** 2 for mass in dist.values())


def fourier_terms(rows: Sequence[Vector], probs: Sequence[Fraction], r: int) -> List[Tuple[Vector, Fraction]]:
    terms: List[Tuple[Vector, Fraction]] = []
    for a in nonzero_vectors(r):
        term = Fraction(1)
        for row, p in zip(rows, probs):
            if dot(a, row):
                term *= 1 - 4 * p * (1 - p)
        terms.append((a, term))
    return terms


def normalized_collision_fourier(rows: Sequence[Vector], probs: Sequence[Fraction], r: int) -> Fraction:
    return Fraction(1, 2**r) * sum(term for _, term in fourier_terms(rows, probs, r))


def cut_gap_bounds(rows: Sequence[Vector], probs: Sequence[Fraction], r: int) -> Tuple[Fraction, Fraction, Fraction, Fraction, int]:
    terms = [term for _, term in fourier_terms(rows, probs, r)]
    max_term = max(terms)
    k_star = sum(1 for term in terms if term == max_term)
    crude_low = Fraction(1, 2**r) * max_term
    crude_high = Fraction(2**r - 1, 2**r) * max_term

    lower = Fraction(k_star, 2**r) * max_term
    second_terms = [term for term in terms if term < max_term]
    if second_terms:
        second = max(second_terms)
        upper = Fraction(1, 2**r) * (k_star * max_term + (2**r - 1 - k_star) * second)
    else:
        upper = lower
    return crude_low, crude_high, lower, upper, k_star


def assert_case(name: str, rows: Sequence[Vector], probs: Sequence[Fraction], r: int) -> str:
    direct = normalized_collision_direct(rows, probs, r)
    fourier = normalized_collision_fourier(rows, probs, r)
    if direct != fourier:
        raise AssertionError(f"{name}: direct {direct} != fourier {fourier}")

    crude_low, crude_high, lower, upper, k_star = cut_gap_bounds(rows, probs, r)
    if not (crude_low <= direct <= crude_high):
        raise AssertionError(f"{name}: crude bounds failed: {crude_low} <= {direct} <= {crude_high}")
    if not (lower <= direct <= upper):
        raise AssertionError(f"{name}: cut-gap bounds failed: {lower} <= {direct} <= {upper}")

    return (
        f"{name}: PASS direct=fourier={direct} "
        f"k_star={k_star} refined=[{lower}, {upper}] crude=[{crude_low}, {crude_high}]"
    )


def main() -> None:
    cases = [
        (
            "r2_generic",
            [(1, 0), (0, 1), (1, 1), (1, 0)],
            [Fraction(1, 3), Fraction(2, 5), Fraction(1, 4), Fraction(3, 7)],
            2,
        ),
        (
            "r3_repeated_rows",
            [(1, 0, 0), (1, 0, 0), (0, 1, 1), (1, 1, 0), (0, 0, 1)],
            [Fraction(1, 5), Fraction(4, 5), Fraction(1, 3), Fraction(2, 7), Fraction(3, 8)],
            3,
        ),
        (
            "r3_half_density_zero_modes",
            [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 1)],
            [Fraction(1, 2), Fraction(1, 3), Fraction(2, 3), Fraction(1, 4)],
            3,
        ),
        (
            "r4_symmetric",
            [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1), (1, 1, 1, 1)],
            [Fraction(1, 4), Fraction(1, 4), Fraction(1, 4), Fraction(1, 4), Fraction(1, 4)],
            4,
        ),
    ]
    for name, rows, probs, r in cases:
        print(assert_case(name, rows, probs, r))


if __name__ == "__main__":
    main()
