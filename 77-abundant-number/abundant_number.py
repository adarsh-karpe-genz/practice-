"""
Problem 77: Check Abundant Number
Difficulty: Beginner / Easy

Problem Statement:
An abundant number (or excessive number) is a positive integer for which
the sum of its proper divisors is strictly greater than the number itself.
Examples:
  12 -> Proper divisors: 1, 2, 3, 4, 6 -> Sum = 16 > 12 -> True
  18 -> Proper divisors: 1, 2, 3, 6, 9 -> Sum = 21 > 18 -> True
  15 -> Proper divisors: 1, 3, 5 -> Sum = 9 < 15 -> False

Concepts:
- Finding proper divisors in O(sqrt(N))
- Abundance degree & abundancy ratio sigma(n) / n
"""

import math


def proper_divisor_sum(n: int) -> int:
    """Compute sum of proper divisors of positive integer n in O(sqrt(n))."""
    if n <= 1:
        return 0
    divisor_sum = 1
    for i in range(2, math.isqrt(n) + 1):
        if n % i == 0:
            divisor_sum += i
            if i != n // i:
                divisor_sum += n // i
    return divisor_sum


def is_abundant(n: int) -> bool:
    """Check if sum of proper divisors of n exceeds n."""
    if n <= 1:
        return False
    return proper_divisor_sum(n) > n


def abundance_degree(n: int) -> int:
    """Return how much sum of proper divisors exceeds n (abundance degree), or 0 if not abundant."""
    if n <= 0:
        return 0
    return max(0, proper_divisor_sum(n) - n)


def abundant_numbers_up_to(limit: int) -> list[int]:
    """Return all abundant numbers in range [1, limit]."""
    return [x for x in range(1, limit + 1) if is_abundant(x)]


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 77: Abundant Number Tests")
    print("=" * 50)

    test_cases = [
        (12, True),
        (18, True),
        (20, True),
        (24, True),
        (15, False),
        (16, False),
        (1, False),
    ]

    for num, expected in test_cases:
        assert is_abundant(num) == expected, f"Failed for {num}"
    assert abundance_degree(12) == 4
    assert abundance_degree(16) == 0
    assert abundant_numbers_up_to(25) == [12, 18, 20, 24]

    print("[PASS] All Abundant Number tests passed successfully!")
