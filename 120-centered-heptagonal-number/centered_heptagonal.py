"""
Problem 120: Check Centered Heptagonal Number
Difficulty: Beginner / Easy

Problem Statement:
A centered heptagonal number is given by:
  CH(n) = (7n^2 - 7n + 2) // 2, for n >= 1.
First few terms: 1, 8, 22, 43, 71, 106, ...

Concepts:
- Centered 7-sided polygon figurate
- Inverse index solver using discriminant 56*val - 7
- Lattice identity: CH(n) == 1 + 7 * T(n - 1)
"""

import math


def get_centered_heptagonal(n: int) -> int:
    """Return the n-th centered heptagonal number."""
    if n < 1:
        raise ValueError("n must be at least 1")
    return (7 * n * n - 7 * n + 2) // 2


def get_centered_heptagonal_index(val: int) -> int | None:
    """Return index n >= 1 such that CH(n) == val, else None."""
    if val < 1:
        return None
    disc = 56 * val - 7
    r = math.isqrt(disc)
    if r * r != disc:
        return None
    numerator = 7 + r
    if numerator % 14 == 0 and numerator // 14 >= 1:
        return numerator // 14
    return None


def is_centered_heptagonal(val: int) -> bool:
    """Check if val is a centered heptagonal number."""
    return get_centered_heptagonal_index(val) is not None


def centered_heptagonal_sequence(count: int) -> list[int]:
    """Generate first count centered heptagonal numbers starting from n=1."""
    return [get_centered_heptagonal(i) for i in range(1, count + 1)]


def verify_centered_heptagonal_lattice_identity(n: int) -> bool:
    """Verify CH(n) == 1 + 7 * ((n - 1) * n // 2)."""
    return get_centered_heptagonal(n) == 1 + 7 * ((n - 1) * n // 2)


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 120: Centered Heptagonal Number Tests")
    print("=" * 50)

    test_cases = [
        (1, 1),
        (2, 8),
        (3, 22),
        (4, 43),
        (5, 71),
        (6, 106),
    ]

    for n, expected in test_cases:
        assert get_centered_heptagonal(n) == expected
        assert get_centered_heptagonal_index(expected) == n
        assert is_centered_heptagonal(expected) is True
        assert verify_centered_heptagonal_lattice_identity(n) is True

    assert is_centered_heptagonal(2) is False
    assert is_centered_heptagonal(10) is False
    assert get_centered_heptagonal_index(30) is None
    assert centered_heptagonal_sequence(5) == [1, 8, 22, 43, 71]

    print("[PASS] All Centered Heptagonal Number tests passed successfully!")
