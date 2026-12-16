"""
Problem 107: Check Pentagonal Number
Difficulty: Beginner / Easy

Problem Statement:
The n-th pentagonal number is given by:
  P(n) = (3n^2 - n) // 2, for n >= 1.
First few pentagonal numbers: 1, 5, 12, 22, 35, 51, 70, ...

Concepts:
- 5-sided figurate numbers
- Inverse pentagonal index solver
- Identity: P(n) = T(n) + 2 * T(n - 1)
"""

import math


def get_pentagonal_number(n: int) -> int:
    """Return the n-th pentagonal number for n >= 1."""
    if n < 1:
        raise ValueError("n must be at least 1")
    return (3 * n * n - n) // 2


def get_pentagonal_index(val: int) -> int | None:
    """Return index n >= 1 such that P(n) == val, else None."""
    if val < 1:
        return None
    disc = 1 + 24 * val
    r = math.isqrt(disc)
    if r * r != disc:
        return None
    numerator = 1 + r
    if numerator % 6 == 0 and numerator // 6 >= 1:
        return numerator // 6
    return None


def is_pentagonal_number(val: int) -> bool:
    """Check if val is a pentagonal number."""
    return get_pentagonal_index(val) is not None


def pentagonal_sequence(count: int) -> list[int]:
    """Generate first count pentagonal numbers n(3n - 1)//2 starting from n=1."""
    return [get_pentagonal_number(i) for i in range(1, count + 1)]


def generalized_pentagonal_sequence(count: int) -> list[int]:
    """Generate generalized pentagonal numbers k(3k - 1)//2 for k = 1, -1, 2, -2..."""
    res = []
    k = 1
    while len(res) < count:
        for val in (k, -k):
            res.append(val * (3 * val - 1) // 2)
            if len(res) == count:
                break
        k += 1
    return res


def verify_pentagonal_triangular_identity(n: int) -> bool:
    """Verify P(n) == T(n) + 2 * T(n - 1)."""
    tri_n = n * (n + 1) // 2
    tri_prev = (n - 1) * n // 2
    return get_pentagonal_number(n) == tri_n + 2 * tri_prev


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 107: Pentagonal Number Tests")
    print("=" * 50)

    test_cases = [
        (1, 1),
        (2, 5),
        (3, 12),
        (4, 22),
        (5, 35),
        (6, 51),
        (7, 70),
    ]

    for n, expected in test_cases:
        assert get_pentagonal_number(n) == expected
        assert get_pentagonal_index(expected) == n
        assert is_pentagonal_number(expected) is True
        assert verify_pentagonal_triangular_identity(n) is True

    assert is_pentagonal_number(2) is False
    assert is_pentagonal_number(10) is False
    assert get_pentagonal_index(20) is None
    assert pentagonal_sequence(5) == [1, 5, 12, 22, 35]
    assert generalized_pentagonal_sequence(6) == [1, 2, 5, 7, 12, 15]

    print("[PASS] All Pentagonal Number tests passed successfully!")
