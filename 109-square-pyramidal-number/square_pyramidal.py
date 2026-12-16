"""
Problem 109: Check Square Pyramidal Number
Difficulty: Beginner / Easy

Problem Statement:
The sum of squares of the first n natural numbers gives the n-th square pyramidal number:
  P(n) = n(n + 1)(2n + 1) // 6, for n >= 1.
First few terms: 1, 5, 14, 30, 55, 91, 140, ...

Concepts:
- Sum of squares formula
- O(log(val)) binary search index inversion
- Tetrahedral identity: P(n) == Te(n) + Te(n - 1)
"""


def get_square_pyramidal(n: int) -> int:
    """Return the n-th square pyramidal number."""
    if n < 1:
        raise ValueError("n must be at least 1")
    return n * (n + 1) * (2 * n + 1) // 6


def get_square_pyramidal_index(val: int) -> int | None:
    """Find index n >= 1 such that P(n) == val in O(log val) time via binary search."""
    if val < 1:
        return None
    lo, hi = 1, 1
    while get_square_pyramidal(hi) < val:
        hi *= 2
    while lo <= hi:
        mid = (lo + hi) // 2
        p = get_square_pyramidal(mid)
        if p == val:
            return mid
        if p < val:
            lo = mid + 1
        else:
            hi = mid - 1
    return None


def is_square_pyramidal(val: int) -> bool:
    """Check if val is a square pyramidal number."""
    return get_square_pyramidal_index(val) is not None


def square_pyramidal_sequence(count: int) -> list[int]:
    """Generate first count square pyramidal numbers starting from n=1."""
    return [get_square_pyramidal(i) for i in range(1, count + 1)]


def verify_tetrahedral_decomposition(n: int) -> bool:
    """Verify P(n) == Te(n) + Te(n - 1) where Te(k) = k(k+1)(k+2)//6."""
    te_n = n * (n + 1) * (n + 2) // 6
    te_prev = (n - 1) * n * (n + 1) // 6
    return get_square_pyramidal(n) == te_n + te_prev


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 109: Square Pyramidal Number Tests")
    print("=" * 50)

    test_cases = [
        (1, 1),
        (2, 5),
        (3, 14),
        (4, 30),
        (5, 55),
        (6, 91),
        (7, 140),
    ]

    for n, expected in test_cases:
        assert get_square_pyramidal(n) == expected
        assert get_square_pyramidal_index(expected) == n
        assert is_square_pyramidal(expected) is True
        assert verify_tetrahedral_decomposition(n) is True

    assert is_square_pyramidal(2) is False
    assert is_square_pyramidal(10) is False
    assert get_square_pyramidal_index(25) is None
    assert square_pyramidal_sequence(5) == [1, 5, 14, 30, 55]

    print("[PASS] All Square Pyramidal Number tests passed successfully!")
