"""
Problem 123: Check Centered Decagonal Number
Difficulty: Beginner / Easy

Problem Statement:
A centered decagonal number is given by:
  CD(n) = 5n(n - 1) + 1, for n >= 1.
First few terms: 1, 11, 31, 61, 101, 151, ...

Concepts:
- Centered 10-gon figurates
- Pronic reduction inverse index solver
- Lattice identity: CD(n) == 1 + 10 * T(n - 1)
"""

import math


def get_centered_decagonal(n: int) -> int:
    """Return the n-th centered decagonal number."""
    if n < 1:
        raise ValueError("n must be at least 1")
    return 5 * n * (n - 1) + 1


def get_centered_decagonal_index(val: int) -> int | None:
    """Return index n >= 1 such that CD(n) == val, else None."""
    if val < 1 or (val - 1) % 5 != 0:
        return None
    k = (val - 1) // 5
    m = math.isqrt(k)
    if m * (m + 1) == k:
        return m + 1
    return None


def is_centered_decagonal(val: int) -> bool:
    """Check if val is a centered decagonal number."""
    return get_centered_decagonal_index(val) is not None


def centered_decagonal_sequence(count: int) -> list[int]:
    """Generate first count centered decagonal numbers starting from n=1."""
    return [get_centered_decagonal(i) for i in range(1, count + 1)]


def verify_centered_decagonal_lattice_identity(n: int) -> bool:
    """Verify CD(n) == 1 + 10 * ((n - 1) * n // 2)."""
    return get_centered_decagonal(n) == 1 + 10 * ((n - 1) * n // 2)


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 123: Centered Decagonal Number Tests")
    print("=" * 50)

    test_cases = [
        (1, 1),
        (2, 11),
        (3, 31),
        (4, 61),
        (5, 101),
        (6, 151),
    ]

    for n, expected in test_cases:
        assert get_centered_decagonal(n) == expected
        assert get_centered_decagonal_index(expected) == n
        assert is_centered_decagonal(expected) is True
        assert verify_centered_decagonal_lattice_identity(n) is True

    assert is_centered_decagonal(2) is False
    assert is_centered_decagonal(12) is False
    assert get_centered_decagonal_index(50) is None
    assert centered_decagonal_sequence(5) == [1, 11, 31, 61, 101]

    print("[PASS] All Centered Decagonal Number tests passed successfully!")
