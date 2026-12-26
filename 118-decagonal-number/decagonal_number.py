"""
Problem 118: Check Decagonal Number
Difficulty: Beginner / Easy

Problem Statement:
A decagonal number represents a 10-sided polygon:
  Dec(n) = 4n^2 - 3n, for n >= 1.
First few decagonal numbers: 1, 10, 27, 52, 85, 126, ...

Concepts:
- 10-sided polygon figurate numbers
- Solving 4n^2 - 3n - val = 0 for index n
- Identity: Dec(n) == T(n) + 7 * T(n - 1)
"""

import math


def get_decagonal_number(n: int) -> int:
    """Return the n-th decagonal number."""
    if n < 1:
        raise ValueError("n must be at least 1")
    return 4 * n * n - 3 * n


def get_decagonal_index(val: int) -> int | None:
    """Return index n >= 1 such that Dec(n) == val, else None."""
    if val < 1:
        return None
    disc = 9 + 16 * val
    r = math.isqrt(disc)
    if r * r != disc:
        return None
    numerator = 3 + r
    if numerator % 8 == 0 and numerator // 8 >= 1:
        return numerator // 8
    return None


def is_decagonal_number(val: int) -> bool:
    """Check if val is a decagonal number."""
    return get_decagonal_index(val) is not None


def decagonal_sequence(count: int) -> list[int]:
    """Generate first count decagonal numbers 4n^2 - 3n starting from n=1."""
    return [get_decagonal_number(i) for i in range(1, count + 1)]


def verify_decagonal_triangular_identity(n: int) -> bool:
    """Verify Dec(n) == T(n) + 7 * T(n - 1)."""
    tri_n = n * (n + 1) // 2
    tri_prev = (n - 1) * n // 2
    return get_decagonal_number(n) == tri_n + 7 * tri_prev


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 118: Decagonal Number Tests")
    print("=" * 50)

    test_cases = [
        (1, 1),
        (2, 10),
        (3, 27),
        (4, 52),
        (5, 85),
        (6, 126),
    ]

    for n, expected in test_cases:
        assert get_decagonal_number(n) == expected
        assert get_decagonal_index(expected) == n
        assert is_decagonal_number(expected) is True
        assert verify_decagonal_triangular_identity(n) is True

    assert is_decagonal_number(2) is False
    assert is_decagonal_number(11) is False
    assert get_decagonal_index(40) is None
    assert decagonal_sequence(5) == [1, 10, 27, 52, 85]

    print("[PASS] All Decagonal Number tests passed successfully!")
