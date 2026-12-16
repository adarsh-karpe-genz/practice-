"""
Problem 103: Check Star Number
Difficulty: Beginner / Easy

Problem Statement:
A star number is a centered figurate number that represents a centered hexagram
(six-pointed star), such as the Chinese checkers board.
The n-th star number is given by the formula:
  S(n) = 6n(n - 1) + 1, for n >= 1.
First few star numbers: 1, 13, 37, 73, 121, 181, 253, ...

Concepts:
- Centered hexagram figurate numbers
- Pronic inverse check & index solver
- Triangular identity: S(n) = 1 + 12 * T(n - 1)
"""

import math


def get_star_number(n: int) -> int:
    """Return the n-th star number for n >= 1."""
    if n < 1:
        raise ValueError("n must be at least 1")
    return 6 * n * (n - 1) + 1


def get_star_index(val: int) -> int | None:
    """Return index n >= 1 such that S(n) == val, else None."""
    if val < 1 or (val - 1) % 6 != 0:
        return None
    k = (val - 1) // 6
    m = math.isqrt(k)
    if m * (m + 1) == k:
        return m + 1
    return None


def is_star_number(val: int) -> bool:
    """Check if val is a star number."""
    return get_star_index(val) is not None


def star_number_sequence(count: int) -> list[int]:
    """Generate first count star numbers 6n(n-1) + 1 starting from n=1."""
    return [get_star_number(i) for i in range(1, count + 1)]


def verify_star_triangular_identity(n: int) -> bool:
    """Verify S(n) == 1 + 12 * ((n - 1) * n // 2) for n >= 1."""
    return get_star_number(n) == 1 + 12 * ((n - 1) * n // 2)


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 103: Star Number Tests")
    print("=" * 50)

    test_cases = [
        (1, 1),
        (2, 13),
        (3, 37),
        (4, 73),
        (5, 121),
        (6, 181),
        (7, 253),
    ]

    for n, expected in test_cases:
        assert get_star_number(n) == expected
        assert get_star_index(expected) == n
        assert is_star_number(expected) is True
        assert verify_star_triangular_identity(n) is True

    assert is_star_number(2) is False
    assert is_star_number(12) is False
    assert get_star_index(50) is None
    assert star_number_sequence(5) == [1, 13, 37, 73, 121]

    print("[PASS] All Star Number tests passed successfully!")
