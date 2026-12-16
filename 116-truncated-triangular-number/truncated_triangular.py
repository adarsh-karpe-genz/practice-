"""
Problem 116: Check Truncated Triangular Number
Difficulty: Beginner / Easy

Problem Statement:
A truncated triangular number removes the corners from an equilateral triangular grid:
  TT(n) = (3n^2 - 3n) // 2 = 3 * T(n - 1), for n >= 2.
First few values for n = 2, 3, 4, 5, 6, 7: 3, 9, 18, 30, 45, 63, ...

Concepts:
- Truncated polygon figurates
- Inverse index solver for n >= 2
- Relation with centered hexagonal numbers: H(n) = 2 * TT(n) + 1
"""

import math


def get_truncated_triangular(n: int) -> int:
    """Return the n-th truncated triangular number for n >= 2."""
    if n < 2:
        raise ValueError("n must be at least 2")
    return (3 * n * n - 3 * n) // 2


def get_truncated_triangular_index(val: int) -> int | None:
    """Return index n >= 2 such that TT(n) == val, else None."""
    if val < 3 or val % 3 != 0:
        return None
    t = val // 3
    disc = 1 + 8 * t
    r = math.isqrt(disc)
    if r * r != disc or (-1 + r) % 2 != 0:
        return None
    k = (-1 + r) // 2
    return k + 1 if k >= 1 else None


def is_truncated_triangular(val: int) -> bool:
    """Check if val is a truncated triangular number."""
    return get_truncated_triangular_index(val) is not None


def truncated_triangular_sequence(count: int) -> list[int]:
    """Generate first count truncated triangular numbers starting from n=2."""
    return [get_truncated_triangular(i) for i in range(2, count + 2)]


def verify_centered_hexagonal_relation(n: int) -> bool:
    """Verify H(n) == 2 * TT(n) + 1 where H(n) = 3n(n - 1) + 1."""
    hex_n = 3 * n * (n - 1) + 1
    return hex_n == 2 * get_truncated_triangular(n) + 1


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 116: Truncated Triangular Number Tests")
    print("=" * 50)

    test_cases = [
        (2, 3),
        (3, 9),
        (4, 18),
        (5, 30),
        (6, 45),
        (7, 63),
    ]

    for n, expected in test_cases:
        assert get_truncated_triangular(n) == expected
        assert get_truncated_triangular_index(expected) == n
        assert is_truncated_triangular(expected) is True
        assert verify_centered_hexagonal_relation(n) is True

    assert is_truncated_triangular(4) is False
    assert is_truncated_triangular(10) is False
    assert get_truncated_triangular_index(20) is None
    assert truncated_triangular_sequence(5) == [3, 9, 18, 30, 45]

    print("[PASS] All Truncated Triangular Number tests passed successfully!")
