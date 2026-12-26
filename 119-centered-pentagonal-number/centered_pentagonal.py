"""
Problem 119: Check Centered Pentagonal Number
Difficulty: Beginner / Easy

Problem Statement:
A centered pentagonal number is given by:
  CP(n) = (5n^2 - 5n + 2) // 2, for n >= 1.
First few terms: 1, 6, 16, 31, 51, 76, ...

Concepts:
- Centered 5-sided polygon figurates
- Inverse index solver using discriminant 40*val - 15
- Lattice identity: CP(n) == 1 + 5 * T(n - 1)
"""

import math


def get_centered_pentagonal(n: int) -> int:
    """Return the n-th centered pentagonal number."""
    if n < 1:
        raise ValueError("n must be at least 1")
    return (5 * n * n - 5 * n + 2) // 2


def get_centered_pentagonal_index(val: int) -> int | None:
    """Return index n >= 1 such that CP(n) == val, else None."""
    if val < 1:
        return None
    disc = 40 * val - 15
    r = math.isqrt(disc)
    if r * r != disc:
        return None
    numerator = 5 + r
    if numerator % 10 == 0 and numerator // 10 >= 1:
        return numerator // 10
    return None


def is_centered_pentagonal(val: int) -> bool:
    """Check if val is a centered pentagonal number."""
    return get_centered_pentagonal_index(val) is not None


def centered_pentagonal_sequence(count: int) -> list[int]:
    """Generate first count centered pentagonal numbers starting from n=1."""
    return [get_centered_pentagonal(i) for i in range(1, count + 1)]


def verify_centered_pentagonal_lattice_identity(n: int) -> bool:
    """Verify CP(n) == 1 + 5 * ((n - 1) * n // 2)."""
    return get_centered_pentagonal(n) == 1 + 5 * ((n - 1) * n // 2)


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 119: Centered Pentagonal Number Tests")
    print("=" * 50)

    test_cases = [
        (1, 1),
        (2, 6),
        (3, 16),
        (4, 31),
        (5, 51),
        (6, 76),
    ]

    for n, expected in test_cases:
        assert get_centered_pentagonal(n) == expected
        assert get_centered_pentagonal_index(expected) == n
        assert is_centered_pentagonal(expected) is True
        assert verify_centered_pentagonal_lattice_identity(n) is True

    assert is_centered_pentagonal(2) is False
    assert is_centered_pentagonal(7) is False
    assert get_centered_pentagonal_index(20) is None
    assert centered_pentagonal_sequence(5) == [1, 6, 16, 31, 51]

    print("[PASS] All Centered Pentagonal Number tests passed successfully!")
