"""
Problem 124: Check Hendecagonal Number (11-gon)
Difficulty: Beginner / Easy

Problem Statement:
A hendecagonal (11-gon) number is given by:
  Hen(n) = (9n^2 - 7n) // 2, for n >= 1.
First few terms: 1, 11, 30, 58, 95, 141, ...

Concepts:
- 11-sided polygon figurate numbers
- Solving 9n^2 - 7n - 2*val = 0 for index n
- Identity: Hen(n) == T(n) + 8 * T(n - 1)
"""

import math


def get_hendecagonal_number(n: int) -> int:
    """Return the n-th hendecagonal number."""
    if n < 1:
        raise ValueError("n must be at least 1")
    return (9 * n * n - 7 * n) // 2


def get_hendecagonal_index(val: int) -> int | None:
    """Return index n >= 1 such that Hen(n) == val, else None."""
    if val < 1:
        return None
    disc = 49 + 72 * val
    r = math.isqrt(disc)
    if r * r != disc:
        return None
    numerator = 7 + r
    if numerator % 18 == 0 and numerator // 18 >= 1:
        return numerator // 18
    return None


def is_hendecagonal_number(val: int) -> bool:
    """Check if val is a hendecagonal number."""
    return get_hendecagonal_index(val) is not None


def hendecagonal_sequence(count: int) -> list[int]:
    """Generate first count hendecagonal numbers starting from n=1."""
    return [get_hendecagonal_number(i) for i in range(1, count + 1)]


def verify_hendecagonal_triangular_identity(n: int) -> bool:
    """Verify Hen(n) == T(n) + 8 * T(n - 1)."""
    tri_n = n * (n + 1) // 2
    tri_prev = (n - 1) * n // 2
    return get_hendecagonal_number(n) == tri_n + 8 * tri_prev


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 124: Hendecagonal Number Tests")
    print("=" * 50)

    test_cases = [
        (1, 1),
        (2, 11),
        (3, 30),
        (4, 58),
        (5, 95),
        (6, 141),
    ]

    for n, expected in test_cases:
        assert get_hendecagonal_number(n) == expected
        assert get_hendecagonal_index(expected) == n
        assert is_hendecagonal_number(expected) is True
        assert verify_hendecagonal_triangular_identity(n) is True

    assert is_hendecagonal_number(2) is False
    assert is_hendecagonal_number(12) is False
    assert get_hendecagonal_index(40) is None
    assert hendecagonal_sequence(5) == [1, 11, 30, 58, 95]

    print("[PASS] All Hendecagonal Number tests passed successfully!")
