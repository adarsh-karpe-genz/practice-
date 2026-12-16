"""
Problem 112: Check Stella Octangula Number
Difficulty: Beginner / Easy

Problem Statement:
A stella octangula number represents a 3D eight-pointed star polyhedron:
  St(n) = n(2n^2 - 1) = 2n^3 - n, for n >= 1.
First few terms: 1, 14, 51, 124, 245, 426, ...

Concepts:
- Cubic growth binary search inversion
- Geometric decomposition: St(n) = O(n) + 8 * Te(n - 1)
"""


def get_stella_octangula(n: int) -> int:
    """Return the n-th stella octangula number."""
    if n < 1:
        raise ValueError("n must be at least 1")
    return n * (2 * n * n - 1)


def get_stella_octangula_index(val: int) -> int | None:
    """Find index n >= 1 such that St(n) == val via binary search."""
    if val < 1:
        return None
    lo, hi = 1, 1
    while get_stella_octangula(hi) < val:
        hi *= 2
    while lo <= hi:
        mid = (lo + hi) // 2
        s = get_stella_octangula(mid)
        if s == val:
            return mid
        if s < val:
            lo = mid + 1
        else:
            hi = mid - 1
    return None


def is_stella_octangula(val: int) -> bool:
    """Check if val is a stella octangula number."""
    return get_stella_octangula_index(val) is not None


def stella_octangula_sequence(count: int) -> list[int]:
    """Generate first count Stella Octangula numbers starting from n=1."""
    return [get_stella_octangula(i) for i in range(1, count + 1)]


def verify_octahedron_plus_eight_tetrahedra(n: int) -> bool:
    """Verify St(n) == O(n) + 8 * Te(n - 1) geometric decomposition."""
    oct_n = n * (2 * n * n + 1) // 3
    te_prev = (n - 1) * n * (n + 1) // 6
    return get_stella_octangula(n) == oct_n + 8 * te_prev


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 112: Stella Octangula Number Tests")
    print("=" * 50)

    test_cases = [
        (1, 1),
        (2, 14),
        (3, 51),
        (4, 124),
        (5, 245),
        (6, 426),
    ]

    for n, expected in test_cases:
        assert get_stella_octangula(n) == expected
        assert get_stella_octangula_index(expected) == n
        assert is_stella_octangula(expected) is True
        assert verify_octahedron_plus_eight_tetrahedra(n) is True

    assert is_stella_octangula(2) is False
    assert is_stella_octangula(15) is False
    assert get_stella_octangula_index(100) is None
    assert stella_octangula_sequence(5) == [1, 14, 51, 124, 245]

    print("[PASS] All Stella Octangula Number tests passed successfully!")
