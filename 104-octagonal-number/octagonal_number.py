"""
Problem 104: Check Octagonal Number
Difficulty: Beginner / Easy

Problem Statement:
An octagonal number represents an 8-gon figurate arrangement:
  Oct(n) = 3n^2 - 2n, for n >= 1.
First few octagonal numbers: 1, 8, 21, 40, 65, 96, 133, ...

Concepts:
- 8-sided figurate numbers
- Quadratic inverse solver 3n^2 - 2n - val = 0
- Identity: Oct(n) = n^2 + 4 * T(n - 1)
"""

import math


def get_octagonal_number(n: int) -> int:
    """Return the n-th octagonal number for n >= 1."""
    if n < 1:
        raise ValueError("n must be at least 1")
    return 3 * n * n - 2 * n


def get_octagonal_index(val: int) -> int | None:
    """Return index n >= 1 such that Oct(n) == val, else None."""
    if val < 1:
        return None
    disc = 4 + 12 * val
    r = math.isqrt(disc)
    if r * r != disc:
        return None
    numerator = 2 + r
    if numerator % 6 == 0 and numerator // 6 >= 1:
        return numerator // 6
    return None


def is_octagonal_number(val: int) -> bool:
    """Check if val is an octagonal number."""
    return get_octagonal_index(val) is not None


def octagonal_sequence(count: int) -> list[int]:
    """Generate first count octagonal numbers 3n^2 - 2n starting from n=1."""
    return [get_octagonal_number(i) for i in range(1, count + 1)]


def verify_octagonal_square_triangular_identity(n: int) -> bool:
    """Verify Oct(n) == n^2 + 4 * ((n - 1) * n // 2)."""
    return get_octagonal_number(n) == n * n + 4 * ((n - 1) * n // 2)


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 104: Octagonal Number Tests")
    print("=" * 50)

    test_cases = [
        (1, 1),
        (2, 8),
        (3, 21),
        (4, 40),
        (5, 65),
        (6, 96),
        (7, 133),
    ]

    for n, expected in test_cases:
        assert get_octagonal_number(n) == expected
        assert get_octagonal_index(expected) == n
        assert is_octagonal_number(expected) is True
        assert verify_octagonal_square_triangular_identity(n) is True

    assert is_octagonal_number(2) is False
    assert is_octagonal_number(10) is False
    assert get_octagonal_index(30) is None
    assert octagonal_sequence(5) == [1, 8, 21, 40, 65]

    print("[PASS] All Octagonal Number tests passed successfully!")
