"""
Problem 102: Centered Hexagonal Number (Hex Number)
Difficulty: Beginner / Easy

Problem Statement:
The n-th centered hexagonal number is given by:
  H(n) = 3n(n - 1) + 1, for n >= 1.
First few terms: 1, 7, 19, 37, 61, 91, 127, ...

Concepts:
- Hexagonal lattice figurate numbers
- Difference of consecutive cubes identity: H(n) = n^3 - (n-1)^3
- Telescoping cube sum: sum_{k=1}^n H(k) == n^3
"""

import math


def get_centered_hexagonal(n: int) -> int:
    """Return the n-th centered hexagonal number for n >= 1."""
    if n < 1:
        raise ValueError("n must be at least 1")
    return 3 * n * (n - 1) + 1


def get_centered_hexagonal_index(val: int) -> int | None:
    """Return index n >= 1 such that H(n) == val, else None."""
    if val < 1:
        return None
    disc = 12 * val - 3
    r = math.isqrt(disc)
    if r * r != disc:
        return None
    numerator = 3 + r
    if numerator % 6 == 0 and numerator // 6 >= 1:
        return numerator // 6
    return None


def is_centered_hexagonal(val: int) -> bool:
    """Check if val is a centered hexagonal number."""
    return get_centered_hexagonal_index(val) is not None


def centered_hexagonal_sequence(count: int) -> list[int]:
    """Generate first count centered hexagonal numbers starting from n=1."""
    return [get_centered_hexagonal(i) for i in range(1, count + 1)]


def verify_hexagonal_cube_sum_identity(n: int) -> bool:
    """Verify telescoping sum identity: sum_{k=1}^n H(k) == n^3."""
    return sum(centered_hexagonal_sequence(n)) == n ** 3


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 102: Centered Hexagonal Number Tests")
    print("=" * 50)

    test_cases = [
        (1, 1),
        (2, 7),
        (3, 19),
        (4, 37),
        (5, 61),
        (6, 91),
        (7, 127),
    ]

    for n, expected in test_cases:
        assert get_centered_hexagonal(n) == expected
        assert get_centered_hexagonal_index(expected) == n
        assert is_centered_hexagonal(expected) is True
        assert verify_hexagonal_cube_sum_identity(n) is True

    assert is_centered_hexagonal(2) is False
    assert is_centered_hexagonal(8) is False
    assert get_centered_hexagonal_index(20) is None
    assert centered_hexagonal_sequence(5) == [1, 7, 19, 37, 61]

    print("[PASS] All Centered Hexagonal Number tests passed successfully!")
