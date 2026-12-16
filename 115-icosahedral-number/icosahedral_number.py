"""
Problem 115: Check Icosahedral Number
Difficulty: Beginner / Easy

Problem Statement:
An icosahedral number represents a regular icosahedron (20-faced polyhedron):
  I(n) = n(5n^2 - 5n + 2) // 2, for n >= 1.
First few terms: 1, 12, 48, 124, 255, ...

Concepts:
- 20-faced Platonic solid figurate representation
- Binary search index inversion
- Binomial basis identity: I(n) = C(n, 1) + 10*C(n, 2) + 15*C(n, 3)
"""

from math import comb


def get_icosahedral_number(n: int) -> int:
    """Return the n-th icosahedral number."""
    if n < 1:
        raise ValueError("n must be at least 1")
    return n * (5 * n * n - 5 * n + 2) // 2


def get_icosahedral_index(val: int) -> int | None:
    """Find index n >= 1 such that I(n) == val via binary search."""
    if val < 1:
        return None
    lo, hi = 1, 1
    while get_icosahedral_number(hi) < val:
        hi *= 2
    while lo <= hi:
        mid = (lo + hi) // 2
        i_val = get_icosahedral_number(mid)
        if i_val == val:
            return mid
        if i_val < val:
            lo = mid + 1
        else:
            hi = mid - 1
    return None


def is_icosahedral_number(val: int) -> bool:
    """Check if val is an icosahedral number."""
    return get_icosahedral_index(val) is not None


def icosahedral_sequence(count: int) -> list[int]:
    """Generate first count icosahedral numbers starting from n=1."""
    return [get_icosahedral_number(i) for i in range(1, count + 1)]


def verify_icosahedral_binomial_identity(n: int) -> bool:
    """Verify I(n) == comb(n, 1) + 10 * comb(n, 2) + 15 * comb(n, 3)."""
    return get_icosahedral_number(n) == comb(n, 1) + 10 * comb(n, 2) + 15 * comb(n, 3)


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 115: Icosahedral Number Tests")
    print("=" * 50)

    test_cases = [
        (1, 1),
        (2, 12),
        (3, 48),
        (4, 124),
        (5, 255),
    ]

    for n, expected in test_cases:
        assert get_icosahedral_number(n) == expected
        assert get_icosahedral_index(expected) == n
        assert is_icosahedral_number(expected) is True
        assert verify_icosahedral_binomial_identity(n) is True

    assert is_icosahedral_number(2) is False
    assert is_icosahedral_number(20) is False
    assert get_icosahedral_index(50) is None
    assert icosahedral_sequence(5) == [1, 12, 48, 124, 255]

    print("[PASS] All Icosahedral Number tests passed successfully!")
