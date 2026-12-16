"""
Problem 117: Check Nonagonal Number
Difficulty: Beginner / Easy

Problem Statement:
A nonagonal (or enneagonal) number represents a 9-sided polygon:
  Non(n) = n(7n - 5) // 2, for n >= 1.
First few nonagonal numbers: 1, 9, 24, 46, 75, 111, ...

Concepts:
- 9-sided polygon figurate numbers
- Solving 7n^2 - 5n - 2*val = 0 for index n
- Identity: Non(n) == T(n) + 6 * T(n - 1)
"""

import math


def get_nonagonal_number(n: int) -> int:
    """Return the n-th nonagonal number."""
    if n < 1:
        raise ValueError("n must be at least 1")
    return n * (7 * n - 5) // 2


def get_nonagonal_index(val: int) -> int | None:
    """Return index n >= 1 such that Non(n) == val, else None."""
    if val < 1:
        return None
    disc = 25 + 56 * val
    r = math.isqrt(disc)
    if r * r != disc:
        return None
    numerator = 5 + r
    if numerator % 14 == 0 and numerator // 14 >= 1:
        return numerator // 14
    return None


def is_nonagonal_number(val: int) -> bool:
    """Check if val is a nonagonal number."""
    return get_nonagonal_index(val) is not None


def nonagonal_sequence(count: int) -> list[int]:
    """Generate first count nonagonal numbers starting from n=1."""
    return [get_nonagonal_number(i) for i in range(1, count + 1)]


def verify_nonagonal_triangular_identity(n: int) -> bool:
    """Verify Non(n) == T(n) + 6 * T(n - 1)."""
    tri_n = n * (n + 1) // 2
    tri_prev = (n - 1) * n // 2
    return get_nonagonal_number(n) == tri_n + 6 * tri_prev


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 117: Nonagonal Number Tests")
    print("=" * 50)

    test_cases = [
        (1, 1),
        (2, 9),
        (3, 24),
        (4, 46),
        (5, 75),
        (6, 111),
    ]

    for n, expected in test_cases:
        assert get_nonagonal_number(n) == expected
        assert get_nonagonal_index(expected) == n
        assert is_nonagonal_number(expected) is True
        assert verify_nonagonal_triangular_identity(n) is True

    assert is_nonagonal_number(2) is False
    assert is_nonagonal_number(10) is False
    assert get_nonagonal_index(30) is None
    assert nonagonal_sequence(5) == [1, 9, 24, 46, 75]

    print("[PASS] All Nonagonal Number tests passed successfully!")
