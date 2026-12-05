"""
Problem 65: Check Harshad Number (Niven Number)
Difficulty: Beginner / Easy

Problem Statement:
A Harshad number (or Niven number) is an integer that is completely divisible
by the sum of its digits.
Example: 18 -> 1 + 8 = 9, and 18 is divisible by 9 (18 % 9 == 0) -> True
Example: 19 -> 1 + 9 = 10, and 19 is not divisible by 10 (19 % 10 != 0) -> False

Concepts:
- Digit summation via modulo and integer division
- Multiple Harshad Number (MHN) recursive quotient check
"""


def digit_sum(n: int) -> int:
    """Compute sum of decimal digits of non-negative integer n."""
    total = 0
    while n > 0:
        total += n % 10
        n //= 10
    return total


def is_harshad_number(n: int) -> bool:
    """Determine if a positive integer is a Harshad number."""
    if n <= 0:
        return False
    return n % digit_sum(n) == 0


def harshad_numbers_in_range(start: int, end: int) -> list[int]:
    """Return all Harshad numbers within [start, end]."""
    return [x for x in range(start, end + 1) if is_harshad_number(x)]


def is_multiple_harshad_number(n: int) -> bool:
    """
    Check if n is a Multiple Harshad Number (MHN): dividing n by its digit sum
    produces another Harshad number (and recursively down to a single-digit Harshad).
    Example: 6804 -> 6804/18=378 -> 378/18=21 -> 21/3=7.
    """
    if not is_harshad_number(n):
        return False
    quotient = n // digit_sum(n)
    if quotient == n:
        return True
    while quotient >= 10:
        if not is_harshad_number(quotient):
            return False
        quotient //= digit_sum(quotient)
    return is_harshad_number(quotient)


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 65: Harshad Number Tests")
    print("=" * 50)

    test_cases = [
        (18, True),
        (19, False),
        (21, True),
        (153, True),
        (42, True),
        (11, False),
        (1, True),
        (0, False),
    ]

    for num, expected in test_cases:
        res = is_harshad_number(num)
        assert res == expected, f"Failed for {num}"
    assert harshad_numbers_in_range(1, 20) == [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 18, 20]
    assert is_multiple_harshad_number(6804) is True
    assert is_multiple_harshad_number(11) is False

    print("[PASS] All Harshad Number tests passed successfully!")
