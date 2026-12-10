"""
Problem 100: Centered Triangular Number (Problem 100 Milestone!)
Difficulty: Beginner / Easy

Problem Statement:
The n-th centered triangular number is given by:
  C_3(n) = (3 * n^2 + 3 * n + 2) // 2, for n >= 0.
First few terms: 1, 4, 10, 19, 31, 46, 64, ...

Concepts:
- Figurate numbers and polygon representations
- Quadratic equation inverse solver (isqrt)
- Identity C_3(n) = 1 + 3 * T_n (triangular numbers)
"""

import math


def get_centered_triangular(n: int) -> int:
    """Return the n-th centered triangular number."""
    if n < 0:
        raise ValueError("n must be non-negative")
    return (3 * n * n + 3 * n + 2) // 2


def get_centered_triangular_index(val: int) -> int | None:
    """Return non-negative index n such that C_3(n) == val, else None."""
    if val < 1:
        return None
    disc = 24 * val - 15
    r = math.isqrt(disc)
    if r * r != disc:
        return None
    numerator = -3 + r
    if numerator >= 0 and numerator % 6 == 0:
        return numerator // 6
    return None


def is_centered_triangular(val: int) -> bool:
    """Check if val is a centered triangular number."""
    return get_centered_triangular_index(val) is not None


def centered_triangular_sequence(count: int) -> list[int]:
    """Generate first count centered triangular numbers starting from n=0."""
    return [get_centered_triangular(i) for i in range(count)]


def verify_triangular_lattice_identity(n: int) -> bool:
    """Verify C_3(n) == 1 + 3 * (n * (n + 1) // 2)."""
    tri_n = n * (n + 1) // 2
    return get_centered_triangular(n) == 1 + 3 * tri_n


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 100: Centered Triangular Number Tests")
    print("=" * 50)

    test_cases = [
        (0, 1),
        (1, 4),
        (2, 10),
        (3, 19),
        (4, 31),
        (5, 46),
        (6, 64),
    ]

    for n, expected in test_cases:
        assert get_centered_triangular(n) == expected
        assert get_centered_triangular_index(expected) == n
        assert is_centered_triangular(expected) is True
        assert verify_triangular_lattice_identity(n) is True

    assert is_centered_triangular(2) is False
    assert is_centered_triangular(5) is False
    assert get_centered_triangular_index(20) is None
    assert centered_triangular_sequence(5) == [1, 4, 10, 19, 31]

    print("[PASS] All Problem 100 Centered Triangular Number tests passed successfully!")
