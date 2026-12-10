"""
Problem 101: Centered Square Number
Difficulty: Beginner / Easy

Problem Statement:
The n-th centered square number is given by:
  C_4(n) = n^2 + (n - 1)^2, for n >= 1 (or 2n(n-1) + 1).
First few terms: 1, 5, 13, 25, 41, 61, 85, ...

Concepts:
- Sum of two consecutive squares: n^2 + (n-1)^2
- Quadratic inverse solver
- Triangular identity: C_4(n) == 1 + 4 * T_{n-1}
"""

import math


def get_centered_square(n: int) -> int:
    """Return the n-th centered square number for n >= 1."""
    if n < 1:
        raise ValueError("n must be at least 1")
    return n * n + (n - 1) * (n - 1)


def get_centered_square_index(val: int) -> int | None:
    """Return index n >= 1 such that C_4(n) == val, else None."""
    if val < 1:
        return None
    disc = 8 * val - 4
    r = math.isqrt(disc)
    if r * r != disc:
        return None
    numerator = 2 + r
    if numerator % 4 == 0 and numerator // 4 >= 1:
        return numerator // 4
    return None


def is_centered_square(val: int) -> bool:
    """Check if val is a centered square number."""
    return get_centered_square_index(val) is not None


def centered_square_sequence(count: int) -> list[int]:
    """Generate first count centered square numbers starting from n=1."""
    return [get_centered_square(i) for i in range(1, count + 1)]


def verify_centered_square_triangular_identity(n: int) -> bool:
    """Verify C_4(n) == 1 + 4 * ((n - 1) * n // 2) for n >= 1."""
    return get_centered_square(n) == 1 + 4 * ((n - 1) * n // 2)


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 101: Centered Square Number Tests")
    print("=" * 50)

    test_cases = [
        (1, 1),
        (2, 5),
        (3, 13),
        (4, 25),
        (5, 41),
        (6, 61),
        (7, 85),
    ]

    for n, expected in test_cases:
        assert get_centered_square(n) == expected
        assert get_centered_square_index(expected) == n
        assert is_centered_square(expected) is True
        assert verify_centered_square_triangular_identity(n) is True

    assert is_centered_square(2) is False
    assert is_centered_square(10) is False
    assert get_centered_square_index(20) is None
    assert centered_square_sequence(5) == [1, 5, 13, 25, 41]

    print("[PASS] All Centered Square Number tests passed successfully!")
