"""
Problem 80: Check Duck Number
Difficulty: Beginner / Easy

Problem Statement:
A Duck Number is a positive number which has at least one zero ('0') in it,
but the zero should not be in the beginning (leading zeros do not count).
Examples:
  1023 -> Has zero, not at start -> True
  2004 -> Has zero, not at start -> True
  70   -> Has zero, not at start -> True
  321  -> No zero -> False
  0123 -> Leading zero (not a Duck number)

Concepts:
- String representation and slicing
- Arithmetic zero-digit extraction
- Zero index position inspection
"""


def is_duck_number(s: str) -> bool:
    """Check if string representation of number has '0' after leading digit."""
    s = s.strip()
    if not s or s.startswith("0") or not s.isdigit():
        return False
    return "0" in s[1:]


def is_duck_number_math(num: int) -> bool:
    """Check if positive integer num is a Duck number purely via arithmetic division."""
    if num <= 0:
        return False
    temp = num
    while temp > 0:
        if temp % 10 == 0:
            return True
        temp //= 10
    return False


def first_zero_index(s: str) -> int:
    """Return 0-based index of the first '0' in a valid Duck number string, else -1."""
    if not is_duck_number(s):
        return -1
    return s.strip().index("0")


def duck_numbers_up_to(limit: int) -> list[int]:
    """Return all positive integer Duck numbers up to limit."""
    return [x for x in range(1, limit + 1) if is_duck_number_math(x)]


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 80: Duck Number Tests")
    print("=" * 50)

    test_cases = [
        ("1023", True),
        ("2004", True),
        ("70", True),
        ("321", False),
        ("0123", False),
        ("0", False),
    ]

    for s, expected in test_cases:
        assert is_duck_number(s) == expected, f"Failed for {s}"
        if s.isdigit() and not s.startswith("0"):
            assert is_duck_number_math(int(s)) == expected

    assert first_zero_index("1023") == 1
    assert first_zero_index("0123") == -1
    assert duck_numbers_up_to(35) == [10, 20, 30]

    print("[PASS] All Duck Number tests passed successfully!")
