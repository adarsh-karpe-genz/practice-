"""
Problem 79: Check Strong Number (Peterson / Krishnamurthy Number)
Difficulty: Beginner / Easy

Problem Statement:
A number is called a Strong Number if the sum of the factorials of each of its
digits is equal to the number itself.
Examples:
  145 -> 1! + 4! + 5! = 1 + 24 + 120 = 145 -> True
  2   -> 2! = 2 -> True
  123 -> 1! + 2! + 3! = 1 + 2 + 6 = 9 != 123 -> False

Concepts:
- Precomputed digit factorials lookup table (0! to 9!)
- Digit extraction via modulo % and division //
- Factorial digit sum comparison
"""

DIGIT_FACTORIALS = [1, 1, 2, 6, 24, 120, 720, 5040, 40320, 362880]


def factorial_digit_sum(n: int) -> int:
    """Return sum of factorials of all digits of positive integer n."""
    if n <= 0:
        return 0
    total = 0
    while n > 0:
        total += DIGIT_FACTORIALS[n % 10]
        n //= 10
    return total


def is_strong_number(n: int) -> bool:
    """Check if sum of factorials of digits of n equals n using O(1) factorial table."""
    if n <= 0:
        return False
    return factorial_digit_sum(n) == n


def strong_numbers_up_to(limit: int) -> list[int]:
    """Return all Strong numbers in range [1, limit]. (Only 1, 2, 145, 40585 exist in base 10)."""
    return [x for x in range(1, limit + 1) if is_strong_number(x)]


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 79: Strong Number Tests")
    print("=" * 50)

    test_cases = [
        (145, True),
        (1, True),
        (2, True),
        (40585, True),
        (123, False),
        (10, False),
    ]

    for num, expected in test_cases:
        assert is_strong_number(num) == expected, f"Failed for {num}"

    assert strong_numbers_up_to(200) == [1, 2, 145]
    assert factorial_digit_sum(123) == 9

    print("[PASS] All Strong Number tests passed successfully!")
