"""
Problem 114: Check Dodecahedral Number
Difficulty: Beginner / Easy

Problem Statement:
A dodecahedral number represents a regular dodecahedron (12-faced polyhedron):
  D(n) = n(3n - 1)(3n - 2) // 2, for n >= 1.
First few terms: 1, 20, 84, 220, 455, ...

Concepts:
- Platonic solid figurate numbers
- Binary search index inversion
- Binomial basis identity: D(n) = C(n, 1) + 18*C(n, 2) + 27*C(n, 3)
"""

from math import comb


def get_dodecahedral_number(n: int) -> int:
    """Return the n-th dodecahedral number."""
    if n < 1:
        raise ValueError("n must be at least 1")
    return n * (3 * n - 1) * (3 * n - 2) // 2


def get_dodecahedral_index(val: int) -> int | None:
    """Find index n >= 1 such that D(n) == val via binary search."""
    if val < 1:
        return None
    lo, hi = 1, 1
    while get_dodecahedral_number(hi) < val:
        hi *= 2
    while lo <= hi:
        mid = (lo + hi) // 2
        d = get_dodecahedral_number(mid)
        if d == val:
            return mid
        if d < val:
            lo = mid + 1
        else:
            hi = mid - 1
    return None


def is_dodecahedral_number(val: int) -> bool:
    """Check if val is a dodecahedral number."""
    return get_dodecahedral_index(val) is not None


def dodecahedral_sequence(count: int) -> list[int]:
    """Generate first count dodecahedral numbers starting from n=1."""
    return [get_dodecahedral_number(i) for i in range(1, count + 1)]


def verify_dodecahedral_binomial_identity(n: int) -> bool:
    """Verify D(n) == comb(n, 1) + 18 * comb(n, 2) + 27 * comb(n, 3)."""
    return get_dodecahedral_number(n) == comb(n, 1) + 18 * comb(n, 2) + 27 * comb(n, 3)


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 114: Dodecahedral Number Tests")
    print("=" * 50)

    test_cases = [
        (1, 1),
        (2, 20),
        (3, 84),
        (4, 220),
        (5, 455),
    ]

    for n, expected in test_cases:
        assert get_dodecahedral_number(n) == expected
        assert get_dodecahedral_index(expected) == n
        assert is_dodecahedral_number(expected) is True
        assert verify_dodecahedral_binomial_identity(n) is True

    assert is_dodecahedral_number(2) is False
    assert is_dodecahedral_number(15) is False
    assert get_dodecahedral_index(50) is None
    assert dodecahedral_sequence(5) == [1, 20, 84, 220, 455]

    print("[PASS] All Dodecahedral Number tests passed successfully!")
