"""
Problem 91: Check Mersenne Number
Difficulty: Beginner / Easy

Problem Statement:
A Mersenne number is any positive integer of the form 2^k - 1, where k >= 1.
Examples: 1, 3, 7, 15, 31, 63, ...

Concepts:
- Bitwise test (n & (n + 1) == 0)
- Exponent extraction via bit_length()
- Factoring composite Mersenne numbers like M_11 = 2047 = 23 * 89
"""

import math


def is_mersenne_number(n: int) -> bool:
    """Check if n is of the form 2^k - 1."""
    if n <= 0:
        return False
    return (n & (n + 1)) == 0


def mersenne_exponent(n: int) -> int | None:
    """Return exponent p such that n = 2^p - 1, or None if n is not a Mersenne number."""
    if not is_mersenne_number(n):
        return None
    return (n + 1).bit_length() - 1


def mersenne_sequence(count: int) -> list[int]:
    """Generate first count Mersenne numbers starting from p=1."""
    return [(1 << p) - 1 for p in range(1, count + 1)]


def mersenne_smallest_factor(p: int) -> int:
    """Return the smallest prime factor of M_p = (1 << p) - 1."""
    if p < 1:
        raise ValueError("Exponent p must be >= 1.")
    m = (1 << p) - 1
    for d in range(2, math.isqrt(m) + 1):
        if m % d == 0:
            return d
    return m


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 91: Mersenne Number Tests")
    print("=" * 50)

    test_cases = [
        (1, True),
        (3, True),
        (7, True),
        (15, True),
        (31, True),
        (63, True),
        (6, False),
        (10, False),
        (0, False),
    ]

    for num, expected in test_cases:
        assert is_mersenne_number(num) == expected, f"Failed for {num}"
    assert mersenne_sequence(5) == [1, 3, 7, 15, 31]
    assert mersenne_exponent(31) == 5
    assert mersenne_exponent(10) is None
    assert mersenne_smallest_factor(11) == 23  # 2^11 - 1 = 2047 = 23 * 89
    assert mersenne_smallest_factor(7) == 127

    print("[PASS] All Mersenne Number tests passed successfully!")
