"""
Problem 126: Check Quartic Number (Fourth Power / Biquadratic Number)
Difficulty: Beginner / Easy

Problem Statement:
A quartic number is the fourth power of an integer: Q(n) = n^4, for n >= 0.
First few terms: 0, 1, 16, 81, 256, 625, 1296, ...

Concepts:
- Nested integer square root math.isqrt(math.isqrt(n))
- Exact fourth-root extractor
- Faulhaber's formula for sum of fourth powers sum_{k=1}^n k^4
"""

import math


def get_quartic_number(n: int) -> int:
    """Return n^4."""
    if n < 0:
        raise ValueError("n must be non-negative")
    return n ** 4


def quartic_root(val: int) -> int | None:
    """Return non-negative integer n such that n^4 == val, else None."""
    if val < 0:
        return None
    r1 = math.isqrt(val)
    if r1 * r1 != val:
        return None
    r2 = math.isqrt(r1)
    return r2 if r2 * r2 == r1 else None


def is_quartic_number(val: int) -> bool:
    """Check if val is an exact 4th power."""
    return quartic_root(val) is not None


def quartic_sequence(count: int) -> list[int]:
    """Generate first count quartic numbers n^4 starting from n=1."""
    return [get_quartic_number(i) for i in range(1, count + 1)]


def sum_quartic_faulhaber(n: int) -> int:
    """Compute sum_{k=1}^n k^4 in O(1) time via Faulhaber's formula."""
    if n <= 0:
        return 0
    return n * (n + 1) * (2 * n + 1) * (3 * n * n + 3 * n - 1) // 30


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 126: Quartic Number Tests")
    print("=" * 50)

    test_cases = [
        (0, 0),
        (1, 1),
        (2, 16),
        (3, 81),
        (4, 256),
        (5, 625),
        (6, 1296),
    ]

    for n, expected in test_cases:
        assert get_quartic_number(n) == expected
        assert quartic_root(expected) == n
        assert is_quartic_number(expected) is True

    assert is_quartic_number(2) is False
    assert is_quartic_number(4) is False
    assert quartic_root(25) is None
    assert quartic_sequence(5) == [1, 16, 81, 256, 625]
    assert sum_quartic_faulhaber(5) == sum(quartic_sequence(5)) == 979

    print("[PASS] All Quartic Number tests passed successfully!")
