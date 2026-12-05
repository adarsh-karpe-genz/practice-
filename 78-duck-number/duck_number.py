"""
Problem 78: Check Duck Number
Difficulty: Beginner / Easy

Problem Statement:
A Duck number is a positive number which has zeroes present in it,
but there should be NO zero at the beginning of the number.
Examples:
  1023 -> Contains 0, no leading 0 -> True (Duck Number)
  50   -> Contains 0, no leading 0 -> True (Duck Number)
  321  -> No 0 -> False
  0123 -> Leading 0 (if treated as string) -> False

Concepts:
- String checking and membership testing
- Arithmetic zero-digit extraction for positive integers
"""


def is_duck_number(s: str) -> bool:
    """Check if string s represents a Duck number."""
    if not s or not s.isdigit() or s[0] == '0':
        return False
    return '0' in s


def is_duck_number_int(n: int) -> bool:
    """Check if positive integer n contains at least one zero digit."""
    if n <= 0:
        return False
    while n > 0:
        if n % 10 == 0:
            return True
        n //= 10
    return False


def count_zero_digits(s: str) -> int:
    """Count zero characters in a valid Duck number string (0 if not a Duck number)."""
    return s.count('0') if is_duck_number(s) else 0


def duck_numbers_in_range(start: int, end: int) -> list[int]:
    """Return all positive integer Duck numbers within [start, end]."""
    return [x for x in range(max(1, start), end + 1) if is_duck_number_int(x)]


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 78: Duck Number Tests")
    print("=" * 50)

    test_cases = [
        ("1023", True),
        ("50", True),
        ("2004", True),
        ("321", False),
        ("0123", False),
        ("0", False),
        ("7", False),
    ]

    for s_val, expected in test_cases:
        assert is_duck_number(s_val) == expected, f"Failed for {s_val}"

    assert is_duck_number_int(1023) is True
    assert is_duck_number_int(321) is False
    assert is_duck_number_int(0) is False
    assert count_zero_digits("2004") == 2
    assert count_zero_digits("0120") == 0
    assert duck_numbers_in_range(1, 25) == [10, 20]

    print("[PASS] All Duck Number tests passed successfully!")
