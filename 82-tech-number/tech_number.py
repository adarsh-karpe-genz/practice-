"""
Problem 82: Check Tech Number
Difficulty: Beginner / Easy

Problem Statement:
A Tech Number is a number with an even number of digits that, when split into two
equal halves, the square of the sum of these halves is equal to the number itself.
Examples:
  2025 -> Split into 20 and 25 -> Sum: 20 + 25 = 45 -> 45^2 = 2025 -> True!
  3025 -> Split into 30 and 25 -> Sum: 30 + 25 = 55 -> 55^2 = 3025 -> True!
  81   -> Split into 8 and 1   -> Sum: 8 + 1 = 9    -> 9^2 = 81    -> True!
  1234 -> Split into 12 and 34 -> Sum: 46           -> 46^2 = 2116 != 1234 -> False

Concepts:
- Even digit length verification
- Arithmetic base-10 splitting without string conversion
- Enumerating Tech numbers by digit width
"""


def is_tech_number(n: int) -> bool:
    """Check if number satisfies Tech Number property."""
    if n < 10:
        return False
    s = str(n)
    if len(s) % 2 != 0:
        return False
    half = len(s) // 2
    first_half = int(s[:half])
    second_half = int(s[half:])
    return (first_half + second_half) ** 2 == n


def is_tech_number_math(n: int) -> bool:
    """Check Tech number property arithmetically using power-of-10 splitting."""
    if n < 10:
        return False
    digits = 0
    temp = n
    while temp > 0:
        digits += 1
        temp //= 10
    if digits % 2 != 0:
        return False
    divisor = 10 ** (digits // 2)
    first_half = n // divisor
    second_half = n % divisor
    return (first_half + second_half) ** 2 == n


def tech_numbers_in_range(start: int, end: int) -> list[int]:
    """Return all Tech numbers within [start, end]."""
    return [x for x in range(max(10, start), end + 1) if is_tech_number_math(x)]


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 82: Tech Number Tests")
    print("=" * 50)

    test_cases = [
        (2025, True),
        (3025, True),
        (9801, True),
        (81, True),
        (1234, False),
        (100, False),
    ]

    for num, expected in test_cases:
        assert is_tech_number(num) == expected, f"Failed for {num}"
        assert is_tech_number_math(num) == expected, f"Math check failed for {num}"

    assert tech_numbers_in_range(10, 9999) == [81, 2025, 3025, 9801]

    print("[PASS] All Tech Number tests passed successfully!")
