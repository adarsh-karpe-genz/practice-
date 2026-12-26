"""
Problem 125: Check Dodecagonal Number (12-gon)
Difficulty: Beginner / Easy

Problem Statement:
A dodecagonal (12-gon) number is given by:
  Dod(n) = 5n^2 - 4n, for n >= 1.
First few terms: 1, 12, 33, 64, 105, 156, ...

Concepts:
- 12-sided polygon figurate numbers
- Solving 5n^2 - 4n - val = 0 for index n
- Identity: Dod(n) == T(n) + 9 * T(n - 1)
"""

import math


def get_dodecagonal_number(n: int) -> int:
    """Return the n-th dodecagonal number."""
    if n < 1:
        raise ValueError("n must be at least 1")
    return 5 * n * n - 4 * n


def get_dodecagonal_index(val: int) -> int | None:
    """Return index n >= 1 such that Dod(n) == val, else None."""
    if val < 1:
        return None
    disc = 16 + 20 * val
    r = math.isqrt(disc)
    if r * r != disc:
        return None
    numerator = 4 + r
    if numerator % 10 == 0 and numerator // 10 >= 1:
        return numerator // 10
    return None


def is_dodecagonal_number(val: int) -> bool:
    """Check if val is a dodecagonal number."""
    return get_dodecagonal_index(val) is not None


def dodecagonal_sequence(count: int) -> list[int]:
    """Generate first count dodecagonal numbers starting from n=1."""
    return [get_dodecagonal_number(i) for i in range(1, count + 1)]


def verify_dodecagonal_triangular_identity(n: int) -> bool:
    """Verify Dod(n) == T(n) + 9 * T(n - 1)."""
    tri_n = n * (n + 1) // 2
    tri_prev = (n - 1) * n // 2
    return get_dodecagonal_number(n) == tri_n + 9 * tri_prev


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 125: Dodecagonal Number Tests")
    print("=" * 50)

    test_cases = [
        (1, 1),
        (2, 12),
        (3, 33),
        (4, 64),
        (5, 105),
        (6, 156),
    ]

    for n, expected in test_cases:
        assert get_dodecagonal_number(n) == expected
        assert get_dodecagonal_index(expected) == n
        assert is_dodecagonal_number(expected) is True
        assert verify_dodecagonal_triangular_identity(n) is True

    assert is_dodecagonal_number(2) is False
    assert is_dodecagonal_number(13) is False
    assert get_dodecagonal_index(50) is None
    assert dodecagonal_sequence(5) == [1, 12, 33, 64, 105]

    print("[PASS] All Dodecagonal Number tests passed successfully!")
