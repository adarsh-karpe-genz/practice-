"""
Problem 108: Check Triangular Number
Difficulty: Beginner / Easy

Problem Statement:
The n-th triangular number is the sum of the first n natural numbers:
  T(n) = n(n + 1) // 2, for n >= 1.
First few terms: 1, 3, 6, 10, 15, 21, 28, ...

Concepts:
- Gauss summation formula & quadratic inverse
- Nicomachus's theorem: sum_{k=1}^n k^3 == T(n)^2
- Consecutive sum identity: T(n) + T(n - 1) == n^2
"""

import math


def get_triangular_number(n: int) -> int:
    """Return the n-th triangular number for n >= 1."""
    if n < 1:
        raise ValueError("n must be at least 1")
    return n * (n + 1) // 2


def get_triangular_index(val: int) -> int | None:
    """Return index n >= 1 such that T(n) == val, else None."""
    if val < 1:
        return None
    disc = 1 + 8 * val
    r = math.isqrt(disc)
    if r * r != disc:
        return None
    numerator = -1 + r
    if numerator % 2 == 0 and numerator // 2 >= 1:
        return numerator // 2
    return None


def is_triangular_number(val: int) -> bool:
    """Check if val is a triangular number."""
    return get_triangular_index(val) is not None


def triangular_sequence(count: int) -> list[int]:
    """Generate first count triangular numbers n(n + 1)//2 starting from n=1."""
    return [get_triangular_number(i) for i in range(1, count + 1)]


def verify_nicomachus_cube_identity(n: int) -> bool:
    """Verify Nicomachus's theorem: sum_{k=1}^n k^3 == T(n)^2."""
    t_n = get_triangular_number(n)
    return sum(k ** 3 for k in range(1, n + 1)) == t_n * t_n


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 108: Triangular Number Tests")
    print("=" * 50)

    test_cases = [
        (1, 1),
        (2, 3),
        (3, 6),
        (4, 10),
        (5, 15),
        (6, 21),
        (7, 28),
    ]

    for n, expected in test_cases:
        assert get_triangular_number(n) == expected
        assert get_triangular_index(expected) == n
        assert is_triangular_number(expected) is True
        assert verify_nicomachus_cube_identity(n) is True

    assert is_triangular_number(2) is False
    assert is_triangular_number(5) is False
    assert get_triangular_index(12) is None
    assert triangular_sequence(5) == [1, 3, 6, 10, 15]

    print("[PASS] All Triangular Number tests passed successfully!")
