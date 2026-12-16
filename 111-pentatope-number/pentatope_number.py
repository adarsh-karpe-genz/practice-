"""
Problem 111: Check Pentatope Number (4D Simplex)
Difficulty: Beginner / Easy

Problem Statement:
A pentatope number represents a 4-dimensional simplex (hypertetrahedron):
  P_5(n) = n(n + 1)(n + 2)(n + 3) // 24, for n >= 1.
First few terms: 1, 5, 15, 35, 70, 126, 210, ...

Concepts:
- Binomial coefficient C(n+3, 4)
- Binary search index inversion
- Sum of tetrahedral numbers identity P_5(n) == sum_{k=1}^n Te(k)
"""


def get_pentatope_number(n: int) -> int:
    """Return the n-th pentatope number."""
    if n < 1:
        raise ValueError("n must be at least 1")
    return n * (n + 1) * (n + 2) * (n + 3) // 24


def get_pentatope_index(val: int) -> int | None:
    """Find index n >= 1 such that P_5(n) == val via binary search."""
    if val < 1:
        return None
    lo, hi = 1, 1
    while get_pentatope_number(hi) < val:
        hi *= 2
    while lo <= hi:
        mid = (lo + hi) // 2
        p = get_pentatope_number(mid)
        if p == val:
            return mid
        if p < val:
            lo = mid + 1
        else:
            hi = mid - 1
    return None


def is_pentatope_number(val: int) -> bool:
    """Check if val is a pentatope number."""
    return get_pentatope_index(val) is not None


def pentatope_sequence(count: int) -> list[int]:
    """Generate first count pentatope numbers starting from n=1."""
    return [get_pentatope_number(i) for i in range(1, count + 1)]


def verify_pentatope_tetrahedral_sum(n: int) -> bool:
    """Verify P_5(n) == sum_{k=1}^n k*(k+1)*(k+2)//6."""
    return get_pentatope_number(n) == sum(k * (k + 1) * (k + 2) // 6 for k in range(1, n + 1))


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 111: Pentatope Number Tests")
    print("=" * 50)

    test_cases = [
        (1, 1),
        (2, 5),
        (3, 15),
        (4, 35),
        (5, 70),
        (6, 126),
        (7, 210),
    ]

    for n, expected in test_cases:
        assert get_pentatope_number(n) == expected
        assert get_pentatope_index(expected) == n
        assert is_pentatope_number(expected) is True
        assert verify_pentatope_tetrahedral_sum(n) is True

    assert is_pentatope_number(2) is False
    assert is_pentatope_number(10) is False
    assert get_pentatope_index(50) is None
    assert pentatope_sequence(5) == [1, 5, 15, 35, 70]

    print("[PASS] All Pentatope Number tests passed successfully!")
