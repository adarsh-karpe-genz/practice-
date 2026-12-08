"""
Problem 87: Check Kaprekar Number
Difficulty: Beginner / Easy

Problem Statement:
A Kaprekar number is a positive integer whose square in that base can be split
into two parts that add up to the original number itself.
Examples:
  9  -> 9^2 = 81  -> 8 + 1 = 9  -> True
  45 -> 45^2 = 2025 -> 20 + 25 = 45 -> True
  55 -> 55^2 = 3025 -> 30 + 25 = 55 -> True
  1  -> 1^2 = 1   -> 0 + 1 = 1  -> True
  10 -> 10^2 = 100 -> split halves don't sum to 10 -> False

Concepts:
- Number squaring
- Splitting digits via string slicing vs modulo 10^d arithmetic
"""


def kaprekar_split(n: int) -> tuple[int, int] | None:
    """
    If n is a Kaprekar number, return its (left_part, right_part) split of n^2
    arithmetically without string slicing; otherwise return None.
    """
    if n <= 0:
        return None
    if n == 1:
        return (0, 1)

    sq = n * n
    divisor = 1
    temp = n
    while temp > 0:
        divisor *= 10
        temp //= 10

    right_val = sq % divisor
    left_val = sq // divisor
    if right_val > 0 and left_val + right_val == n:
        return (left_val, right_val)
    return None


def is_kaprekar_number(n: int) -> bool:
    """Check if n is a Kaprekar number."""
    return kaprekar_split(n) is not None


def kaprekar_numbers_in_range(start: int, end: int) -> list[int]:
    """Return all Kaprekar numbers in [start, end]."""
    return [x for x in range(start, end + 1) if is_kaprekar_number(x)]


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 87: Kaprekar Number Tests")
    print("=" * 50)

    test_cases = [
        (1, True),
        (9, True),
        (45, True),
        (55, True),
        (297, True),
        (10, False),
        (12, False),
        (100, False),
    ]

    for num, expected in test_cases:
        assert is_kaprekar_number(num) == expected, f"Failed for {num}"

    assert kaprekar_split(297) == (88, 209)
    assert kaprekar_split(10) is None
    assert kaprekar_numbers_in_range(1, 100) == [1, 9, 45, 55, 99]

    print("[PASS] All Kaprekar Number tests passed successfully!")
