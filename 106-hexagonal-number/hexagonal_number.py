"""
Problem 106: Check Hexagonal Number
Difficulty: Beginner / Easy

Problem Statement:
A hexagonal number represents a regular hexagon:
  Hex(n) = 2n^2 - n = n(2n - 1), for n >= 1.
Every hexagonal number is also an odd-indexed triangular number: Hex(n) = T(2n - 1).

Concepts:
- 6-sided figurate numbers
- Quadratic inverse solver 2n^2 - n - val = 0
- Identity verification against triangular numbers T(2n - 1)
"""

import math


def get_hexagonal_number(n: int) -> int:
    """Return the n-th hexagonal number for n >= 1."""
    if n < 1:
        raise ValueError("n must be at least 1")
    return 2 * n * n - n


def get_hexagonal_index(val: int) -> int | None:
    """Return index n >= 1 such that Hex(n) == val, else None."""
    if val < 1:
        return None
    disc = 1 + 8 * val
    r = math.isqrt(disc)
    if r * r != disc:
        return None
    numerator = 1 + r
    if numerator % 4 == 0 and numerator // 4 >= 1:
        return numerator // 4
    return None


def is_hexagonal_number(val: int) -> bool:
    """Check if val is a hexagonal number."""
    return get_hexagonal_index(val) is not None


def hexagonal_sequence(count: int) -> list[int]:
    """Generate first count hexagonal numbers n(2n - 1) starting from n=1."""
    return [get_hexagonal_number(i) for i in range(1, count + 1)]


def verify_hexagonal_is_odd_triangular(n: int) -> bool:
    """Verify Hex(n) == T(2n - 1) where T(k) = k*(k+1)//2."""
    k = 2 * n - 1
    return get_hexagonal_number(n) == k * (k + 1) // 2


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 106: Hexagonal Number Tests")
    print("=" * 50)

    test_cases = [
        (1, 1),
        (2, 6),
        (3, 15),
        (4, 28),
        (5, 45),
        (6, 66),
        (7, 91),
    ]

    for n, expected in test_cases:
        assert get_hexagonal_number(n) == expected
        assert get_hexagonal_index(expected) == n
        assert is_hexagonal_number(expected) is True
        assert verify_hexagonal_is_odd_triangular(n) is True

    assert is_hexagonal_number(2) is False
    assert is_hexagonal_number(5) is False
    assert get_hexagonal_index(20) is None
    assert hexagonal_sequence(5) == [1, 6, 15, 28, 45]

    print("[PASS] All Hexagonal Number tests passed successfully!")
