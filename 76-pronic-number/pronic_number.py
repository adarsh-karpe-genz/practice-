"""
Problem 76: Check Pronic Number (Heteromecic Number)
Difficulty: Beginner / Easy

Problem Statement:
A pronic number (or oblong number) is a number that is the product of two
consecutive integers: n = k * (k + 1) for some non-negative integer k.
Examples:
  6  = 2 * 3   -> True
  12 = 3 * 4   -> True
  20 = 4 * 5   -> True
  8            -> False (no consecutive ints product to 8)
  0  = 0 * 1   -> True

Concepts:
- Consecutive integer multiplication
- Integer square root math.isqrt()
- Partial sum identity sum_{k=1}^n k*(k+1) = n*(n+1)*(n+2) // 3
"""

import math


def is_pronic(n: int) -> bool:
    """Check if n is a pronic number (k * (k + 1))."""
    if n < 0:
        return False
    k = math.isqrt(n)
    return k * (k + 1) == n


def pronic_factors(n: int) -> tuple[int, int] | None:
    """Return consecutive factors (k, k + 1) if n is pronic, else None."""
    if n < 0:
        return None
    k = math.isqrt(n)
    return (k, k + 1) if k * (k + 1) == n else None


def pronic_numbers_sequence(count: int) -> list[int]:
    """Generate the first count Pronic numbers k*(k+1) starting from k=0."""
    return [k * (k + 1) for k in range(count)]


def sum_pronic_up_to_index(n: int) -> int:
    """Compute sum_{k=0}^n k*(k+1) in O(1) time via closed form n*(n+1)*(n+2)//3."""
    if n < 0:
        return 0
    return n * (n + 1) * (n + 2) // 3


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 76: Pronic Number Tests")
    print("=" * 50)

    test_cases = [
        (0, True),
        (2, True),
        (6, True),
        (12, True),
        (20, True),
        (42, True),
        (8, False),
        (10, False),
        (25, False),
    ]

    for num, expected in test_cases:
        assert is_pronic(num) == expected, f"Failed for {num}"

    assert pronic_numbers_sequence(6) == [0, 2, 6, 12, 20, 30]
    assert pronic_factors(42) == (6, 7)
    assert pronic_factors(10) is None
    assert sum_pronic_up_to_index(5) == sum(pronic_numbers_sequence(6)) == 70

    print("[PASS] All Pronic Number tests passed successfully!")
