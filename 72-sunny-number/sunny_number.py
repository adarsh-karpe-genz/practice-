"""
Problem 72: Check Sunny Number
Difficulty: Beginner / Easy

Problem Statement:
A number N is called a Sunny Number if N + 1 is a perfect square.
Examples:
  8  -> 8 + 1 = 9 (which is 3^2)   -> True (Sunny Number)
  15 -> 15 + 1 = 16 (which is 4^2) -> True (Sunny Number)
  3  -> 3 + 1 = 4 (which is 2^2)   -> True (Sunny Number)
  10 -> 10 + 1 = 11 (not a square) -> False

Concepts:
- math.isqrt() integer square root checking
- Closed-form k-th non-negative Sunny number formula k^2 - 1
"""

import math


def is_sunny_number(n: int) -> bool:
    """Check if n + 1 is a perfect square."""
    if n < 0:
        return False
    target = n + 1
    root = math.isqrt(target)
    return root * root == target


def sunny_root(n: int) -> int | None:
    """Return integer root r such that n + 1 == r^2, or None if n is not Sunny."""
    if not is_sunny_number(n):
        return None
    return math.isqrt(n + 1)


def sunny_numbers_up_to(limit: int) -> list[int]:
    """Return all Sunny numbers up to limit using closed-form generator r^2 - 1."""
    res = []
    r = 1
    while r * r - 1 <= limit:
        res.append(r * r - 1)
        r += 1
    return res


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 72: Sunny Number Tests")
    print("=" * 50)

    test_cases = [
        (8, True),
        (15, True),
        (3, True),
        (0, True),
        (24, True),
        (10, False),
        (14, False),
    ]

    for num, expected in test_cases:
        assert is_sunny_number(num) == expected, f"Failed for {num}"

    assert sunny_root(8) == 3
    assert sunny_root(10) is None
    assert sunny_numbers_up_to(30) == [0, 3, 8, 15, 24]

    print("[PASS] All Sunny Number tests passed successfully!")
