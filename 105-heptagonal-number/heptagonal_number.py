"""
Problem 105: Check Heptagonal Number
Difficulty: Beginner / Easy

Problem Statement:
A heptagonal number represents a regular 7-sided polygon:
  Hep(n) = (5n^2 - 3n) // 2, for n >= 1.
First few heptagonal numbers: 1, 7, 18, 34, 55, 81, 112, ...

Concepts:
- 7-sided figurate numbers
- Quadratic inverse solver 5n^2 - 3n - 2*val = 0
- Identity: Hep(n) = T(n) + 4 * T(n - 1)
"""

import math


def get_heptagonal_number(n: int) -> int:
    """Return the n-th heptagonal number for n >= 1."""
    if n < 1:
        raise ValueError("n must be at least 1")
    return (5 * n * n - 3 * n) // 2


def get_heptagonal_index(val: int) -> int | None:
    """Return index n >= 1 such that Hep(n) == val, else None."""
    if val < 1:
        return None
    disc = 9 + 40 * val
    r = math.isqrt(disc)
    if r * r != disc:
        return None
    numerator = 3 + r
    if numerator % 10 == 0 and numerator // 10 >= 1:
        return numerator // 10
    return None


def is_heptagonal_number(val: int) -> bool:
    """Check if val is a heptagonal number."""
    return get_heptagonal_index(val) is not None


def heptagonal_sequence(count: int) -> list[int]:
    """Generate first count heptagonal numbers (5n^2 - 3n)//2 starting from n=1."""
    return [get_heptagonal_number(i) for i in range(1, count + 1)]


def verify_heptagonal_triangular_identity(n: int) -> bool:
    """Verify Hep(n) == T(n) + 4 * T(n - 1)."""
    tri_n = n * (n + 1) // 2
    tri_prev = (n - 1) * n // 2
    return get_heptagonal_number(n) == tri_n + 4 * tri_prev


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 105: Heptagonal Number Tests")
    print("=" * 50)

    test_cases = [
        (1, 1),
        (2, 7),
        (3, 18),
        (4, 34),
        (5, 55),
        (6, 81),
        (7, 112),
    ]

    for n, expected in test_cases:
        assert get_heptagonal_number(n) == expected
        assert get_heptagonal_index(expected) == n
        assert is_heptagonal_number(expected) is True
        assert verify_heptagonal_triangular_identity(n) is True

    assert is_heptagonal_number(2) is False
    assert is_heptagonal_number(10) is False
    assert get_heptagonal_index(25) is None
    assert heptagonal_sequence(5) == [1, 7, 18, 34, 55]

    print("[PASS] All Heptagonal Number tests passed successfully!")
