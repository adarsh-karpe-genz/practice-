"""
Problem 78: Check Deficient Number
Difficulty: Beginner / Easy

Problem Statement:
A deficient number is a positive integer for which the sum of its proper divisors
is strictly less than the number itself.
Examples:
  15 -> Divisors: 1, 3, 5 -> Sum = 9 < 15 -> True
  21 -> Divisors: 1, 3, 7 -> Sum = 11 < 21 -> True
  12 -> Divisors: 1, 2, 3, 4, 6 -> Sum = 16 > 12 -> False

Concepts:
- Proper divisors summation in O(sqrt(N))
- Comparison with original number
- Number theory classifications: abundant, perfect, deficient
"""

import math


def proper_divisor_sum(n: int) -> int:
    """Compute sum of proper divisors of positive integer n in O(sqrt(N))."""
    if n <= 1:
        return 0
    divisor_sum = 1
    for i in range(2, math.isqrt(n) + 1):
        if n % i == 0:
            divisor_sum += i
            if i != n // i:
                divisor_sum += n // i
    return divisor_sum


def is_deficient(n: int) -> bool:
    """Check if sum of proper divisors of n is less than n."""
    if n <= 0:
        return False
    if n == 1:
        return True
    return proper_divisor_sum(n) < n


def deficiency_value(n: int) -> int:
    """Return 2n - sigma(n) = n - proper_divisor_sum(n) in O(sqrt(N)) time."""
    if n <= 0:
        return 0
    return n - proper_divisor_sum(n)


def deficient_numbers_up_to(limit: int) -> list[int]:
    """Return all deficient numbers in range [1, limit]."""
    return [x for x in range(1, limit + 1) if is_deficient(x)]


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 78: Deficient Number Tests")
    print("=" * 50)

    test_cases = [
        (15, True),
        (21, True),
        (1, True),
        (14, True),
        (12, False),
        (18, False),
        (6, False),
    ]

    for num, expected in test_cases:
        assert is_deficient(num) == expected, f"Failed for {num}"
    assert deficiency_value(15) == 6
    assert deficiency_value(8) == 1
    assert deficient_numbers_up_to(10) == [1, 2, 3, 4, 5, 7, 8, 9, 10]

    print("[PASS] All Deficient Number tests passed successfully!")
