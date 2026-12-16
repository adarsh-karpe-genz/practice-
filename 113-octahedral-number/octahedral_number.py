"""
Problem 113: Check Octahedral Number
Difficulty: Beginner / Easy

Problem Statement:
An octahedral number counts spheres in an octahedron:
  O(n) = n(2n^2 + 1) // 3, for n >= 1.
First few terms: 1, 6, 19, 44, 85, 146, ...

Concepts:
- Polyhedral figurate numbers
- Binary search index inversion
- Sum of consecutive square pyramidal numbers: O(n) == P(n) + P(n - 1)
"""


def get_octahedral_number(n: int) -> int:
    """Return the n-th octahedral number."""
    if n < 1:
        raise ValueError("n must be at least 1")
    return n * (2 * n * n + 1) // 3


def get_octahedral_index(val: int) -> int | None:
    """Find index n >= 1 such that O(n) == val via binary search."""
    if val < 1:
        return None
    lo, hi = 1, 1
    while get_octahedral_number(hi) < val:
        hi *= 2
    while lo <= hi:
        mid = (lo + hi) // 2
        o = get_octahedral_number(mid)
        if o == val:
            return mid
        if o < val:
            lo = mid + 1
        else:
            hi = mid - 1
    return None


def is_octahedral_number(val: int) -> bool:
    """Check if val is an octahedral number."""
    return get_octahedral_index(val) is not None


def octahedral_sequence(count: int) -> list[int]:
    """Generate first count octahedral numbers starting from n=1."""
    return [get_octahedral_number(i) for i in range(1, count + 1)]


def verify_square_pyramidal_sum_identity(n: int) -> bool:
    """Verify O(n) == P(n) + P(n - 1) where P(k) = k(k+1)(2k+1)//6."""
    p_n = n * (n + 1) * (2 * n + 1) // 6
    p_prev = (n - 1) * n * (2 * n - 1) // 6
    return get_octahedral_number(n) == p_n + p_prev


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 113: Octahedral Number Tests")
    print("=" * 50)

    test_cases = [
        (1, 1),
        (2, 6),
        (3, 19),
        (4, 44),
        (5, 85),
        (6, 146),
    ]

    for n, expected in test_cases:
        assert get_octahedral_number(n) == expected
        assert get_octahedral_index(expected) == n
        assert is_octahedral_number(expected) is True
        assert verify_square_pyramidal_sum_identity(n) is True

    assert is_octahedral_number(2) is False
    assert is_octahedral_number(7) is False
    assert get_octahedral_index(50) is None
    assert octahedral_sequence(5) == [1, 6, 19, 44, 85]

    print("[PASS] All Octahedral Number tests passed successfully!")
