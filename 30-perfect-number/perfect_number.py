"""
Problem 30: Check Perfect Number
Difficulty: Beginner / Easy

Problem Statement:
A perfect number is a positive integer that is equal to the sum of its
proper divisors (all divisors excluding the number itself).
Examples:
  6  is perfect  -> divisors: 1, 2, 3  -> 1+2+3 = 6  [OK]
  28 is perfect  -> divisors: 1,2,4,7,14 -> sum = 28  [OK]
  12 is NOT      -> divisors: 1,2,3,4,6  -> sum = 16  [FAIL]

Concepts:
- Loop to find divisors up to sqrt(N) for efficiency O(sqrt(N))
- Pair divisors trick: if i divides n, then n//i also divides n
- Edge case: 1 is not a perfect number
"""

import math


def proper_divisor_sum(n: int) -> int:
    """Compute the sum of proper divisors of positive integer n in O(sqrt(n))."""
    if n < 2:
        return 0
    divisor_sum = 1
    for i in range(2, int(math.isqrt(n)) + 1):
        if n % i == 0:
            divisor_sum += i
            if i != n // i:
                divisor_sum += n // i
    return divisor_sum


def is_perfect_number(n: int) -> bool:
    """Check if n is a perfect number using O(sqrt(N)) divisor search."""
    if n < 2:
        return False
    return proper_divisor_sum(n) == n


def classify_aliquot_sum(n: int) -> str:
    """Classify integer n >= 2 as 'perfect', 'abundant', or 'deficient'."""
    if n < 1:
        raise ValueError("Input must be a positive integer.")
    if n == 1:
        return "deficient"
    s = proper_divisor_sum(n)
    if s == n:
        return "perfect"
    return "abundant" if s > n else "deficient"


def generate_even_perfect_number(p: int) -> int | None:
    """Generate even perfect number 2^(p-1) * (2^p - 1) if (2^p - 1) is a Mersenne prime."""
    def _is_prime(k: int) -> bool:
        if k < 2:
            return False
        for d in range(2, int(k**0.5) + 1):
            if k % d == 0:
                return False
        return True

    if not _is_prime(p):
        return None
    mersenne = (1 << p) - 1
    if _is_prime(mersenne):
        return (1 << (p - 1)) * mersenne
    return None


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 30: Perfect Number Tests")
    print("=" * 50)

    test_cases = [
        (6, True),
        (28, True),
        (496, True),
        (8128, True),
        (12, False),
        (1, False),
        (0, False),
        (100, False),
    ]

    for num, expected in test_cases:
        res = is_perfect_number(num)
        assert res == expected, f"Failed for {num}"
    assert generate_even_perfect_number(2) == 6
    assert generate_even_perfect_number(3) == 28
    assert generate_even_perfect_number(5) == 496

    assert classify_aliquot_sum(6) == "perfect"
    assert classify_aliquot_sum(12) == "abundant"
    assert classify_aliquot_sum(8) == "deficient"

    print("[PASS] All Perfect Number tests passed successfully!")
