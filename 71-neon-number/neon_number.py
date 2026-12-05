"""
Problem 71: Check Neon Number
Difficulty: Beginner / Easy

Problem Statement:
A positive integer is called a Neon Number if the sum of the digits of its
square equals the number itself.
Examples:
  9 -> 9^2 = 81 -> 8 + 1 = 9  -> True (Neon Number)
  1 -> 1^2 = 1  -> 1          -> True (Neon Number)
  0 -> 0^2 = 0  -> 0          -> True (Neon Number)
  12 -> 12^2 = 144 -> 1 + 4 + 4 = 9 != 12 -> False

Concepts:
- Number squaring
- Arithmetic vs string digit summation
"""


def is_neon_number(n: int) -> bool:
    """Check if the sum of digits of n^2 equals n."""
    if n < 0:
        return False
    sq = n * n
    digit_sum = sum(int(digit) for digit in str(sq))
    return digit_sum == n


def is_neon_number_math(n: int) -> bool:
    """Check Neon property purely via modulo and integer division."""
    if n < 0:
        return False
    sq = n * n
    digit_sum = 0
    while sq > 0:
        digit_sum += sq % 10
        sq //= 10
    return digit_sum == n


def neon_numbers_up_to(limit: int) -> list[int]:
    """Return all Neon numbers up to limit (only 0, 1, 9 exist in base 10)."""
    return [x for x in range(limit + 1) if is_neon_number_math(x)]


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 71: Neon Number Tests")
    print("=" * 50)

    test_cases = [
        (9, True),
        (1, True),
        (0, True),
        (12, False),
        (45, False),
        (8, False),
    ]

    for num, expected in test_cases:
        assert is_neon_number(num) == expected, f"Failed for {num}"
        assert is_neon_number_math(num) == expected, f"Math check failed for {num}"
    assert neon_numbers_up_to(1000) == [0, 1, 9]

    print("[PASS] All Neon Number tests passed successfully!")
