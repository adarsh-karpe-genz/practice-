"""
Problem 121: Check Centered Octagonal Number
Difficulty: Beginner / Easy

Problem Statement:
A centered octagonal number is given by:
  CO(n) = 4n^2 - 4n + 1 = (2n - 1)^2, for n >= 1.
Every centered octagonal number is an odd perfect square!

Concepts:
- Figurate relationship to odd squares (2n-1)^2
- Inverse index solver (isqrt(val) + 1) // 2
- Lattice identity: CO(n) == 1 + 8 * T(n - 1)
"""

import math


def get_centered_octagonal(n: int) -> int:
    """Return the n-th centered octagonal number."""
    if n < 1:
        raise ValueError("n must be at least 1")
    return (2 * n - 1) ** 2


def get_centered_octagonal_index(val: int) -> int | None:
    """Return index n >= 1 such that CO(n) == val, else None."""
    if val < 1:
        return None
    r = math.isqrt(val)
    if r * r == val and r % 2 == 1:
        return (r + 1) // 2
    return None


def is_centered_octagonal(val: int) -> bool:
    """Check if val is an odd perfect square."""
    return get_centered_octagonal_index(val) is not None


def centered_octagonal_sequence(count: int) -> list[int]:
    """Generate first count centered octagonal numbers starting from n=1."""
    return [get_centered_octagonal(i) for i in range(1, count + 1)]


def verify_centered_octagonal_lattice_identity(n: int) -> bool:
    """Verify CO(n) == 1 + 8 * ((n - 1) * n // 2)."""
    return get_centered_octagonal(n) == 1 + 8 * ((n - 1) * n // 2)


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 121: Centered Octagonal Number Tests")
    print("=" * 50)

    test_cases = [
        (1, 1),
        (2, 9),
        (3, 25),
        (4, 49),
        (5, 81),
        (6, 121),
    ]

    for n, expected in test_cases:
        assert get_centered_octagonal(n) == expected
        assert get_centered_octagonal_index(expected) == n
        assert is_centered_octagonal(expected) is True
        assert verify_centered_octagonal_lattice_identity(n) is True

    assert is_centered_octagonal(4) is False
    assert is_centered_octagonal(16) is False
    assert get_centered_octagonal_index(10) is None
    assert centered_octagonal_sequence(5) == [1, 9, 25, 49, 81]

    print("[PASS] All Centered Octagonal Number tests passed successfully!")
