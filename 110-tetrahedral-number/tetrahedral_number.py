"""
Problem 110: Check Tetrahedral Number (Triangular Pyramidal)
Difficulty: Beginner / Easy

Problem Statement:
A tetrahedral number is the sum of the first n triangular numbers:
  Te(n) = n(n + 1)(n + 2) // 6, for n >= 1.
First few terms: 1, 4, 10, 20, 35, 56, 84, ...

Concepts:
- Binomial coefficient C(n+2, 3)
- O(log val) binary search index inversion
- Triangular sum verification Te(n) == sum_{k=1}^n T(k)
"""


def get_tetrahedral(n: int) -> int:
    """Return the n-th tetrahedral number."""
    if n < 1:
        raise ValueError("n must be at least 1")
    return n * (n + 1) * (n + 2) // 6


def get_tetrahedral_index(val: int) -> int | None:
    """Find index n >= 1 such that Te(n) == val via exponential + binary search."""
    if val < 1:
        return None
    lo, hi = 1, 1
    while get_tetrahedral(hi) < val:
        hi *= 2
    while lo <= hi:
        mid = (lo + hi) // 2
        t = get_tetrahedral(mid)
        if t == val:
            return mid
        if t < val:
            lo = mid + 1
        else:
            hi = mid - 1
    return None


def is_tetrahedral(val: int) -> bool:
    """Check if val is a tetrahedral number."""
    return get_tetrahedral_index(val) is not None


def tetrahedral_sequence(count: int) -> list[int]:
    """Generate first count tetrahedral numbers starting from n=1."""
    return [get_tetrahedral(i) for i in range(1, count + 1)]


def verify_triangular_sum_identity(n: int) -> bool:
    """Verify Te(n) == sum_{k=1}^n k*(k + 1)//2."""
    return get_tetrahedral(n) == sum(k * (k + 1) // 2 for k in range(1, n + 1))


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 110: Tetrahedral Number Tests")
    print("=" * 50)

    test_cases = [
        (1, 1),
        (2, 4),
        (3, 10),
        (4, 20),
        (5, 35),
        (6, 56),
        (7, 84),
    ]

    for n, expected in test_cases:
        assert get_tetrahedral(n) == expected
        assert get_tetrahedral_index(expected) == n
        assert is_tetrahedral(expected) is True
        assert verify_triangular_sum_identity(n) is True

    assert is_tetrahedral(2) is False
    assert is_tetrahedral(5) is False
    assert get_tetrahedral_index(15) is None
    assert tetrahedral_sequence(5) == [1, 4, 10, 20, 35]

    print("[PASS] All Tetrahedral Number tests passed successfully!")
