"""
Problem 122: Check Centered Nonagonal Number
Difficulty: Beginner / Easy

Problem Statement:
A centered nonagonal (enneagonal) number is given by:
  CN(n) = (9n^2 - 9n + 2) // 2, for n >= 1.
First few terms: 1, 10, 28, 55, 91, 136, ...

Concepts:
- Centered 9-gon figurate representation
- Inverse index solver using discriminant 72*val + 9
- Lattice identity: CN(n) == 1 + 9 * T(n - 1)
"""

import math


def get_centered_nonagonal(n: int) -> int:
    """Return the n-th centered nonagonal number."""
    if n < 1:
        raise ValueError("n must be at least 1")
    return (9 * n * n - 9 * n + 2) // 2


def get_centered_nonagonal_index(val: int) -> int | None:
    """Return index n >= 1 such that CN(n) == val, else None."""
    if val < 1:
        return None
    disc = 72 * val + 9
    r = math.isqrt(disc)
    if r * r != disc:
        return None
    numerator = 9 + r
    if numerator % 18 == 0 and numerator // 18 >= 1:
        return numerator // 18
    return None


def is_centered_nonagonal(val: int) -> bool:
    """Check if val is a centered nonagonal number."""
    return get_centered_nonagonal_index(val) is not None


def centered_nonagonal_sequence(count: int) -> list[int]:
    """Generate first count centered nonagonal numbers starting from n=1."""
    return [get_centered_nonagonal(i) for i in range(1, count + 1)]


def verify_centered_nonagonal_lattice_identity(n: int) -> bool:
    """Verify CN(n) == 1 + 9 * ((n - 1) * n // 2)."""
    return get_centered_nonagonal(n) == 1 + 9 * ((n - 1) * n // 2)


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 122: Centered Nonagonal Number Tests")
    print("=" * 50)

    test_cases = [
        (1, 1),
        (2, 10),
        (3, 28),
        (4, 55),
        (5, 91),
        (6, 136),
    ]

    for n, expected in test_cases:
        assert get_centered_nonagonal(n) == expected
        assert get_centered_nonagonal_index(expected) == n
        assert is_centered_nonagonal(expected) is True
        assert verify_centered_nonagonal_lattice_identity(n) is True

    assert is_centered_nonagonal(2) is False
    assert is_centered_nonagonal(15) is False
    assert get_centered_nonagonal_index(40) is None
    assert centered_nonagonal_sequence(5) == [1, 10, 28, 55, 91]

    print("[PASS] All Centered Nonagonal Number tests passed successfully!")
