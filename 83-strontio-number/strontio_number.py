"""
Problem 83: Check Strontio Number
Difficulty: Beginner / Easy

Problem Statement:
A four-digit number is called a Strontio number if multiplying it by 2
produces a number whose tens and hundreds digits are identical.
Examples:
  1386 -> 1386 * 2 = 2772 -> Hundreds: 7, Tens: 7 -> True
  1221 -> 1221 * 2 = 2442 -> Hundreds: 4, Tens: 4 -> True
  1000 -> 1000 * 2 = 2000 -> Hundreds: 0, Tens: 0 -> True
  1234 -> 1234 * 2 = 2468 -> Hundreds: 4, Tens: 6 -> False

Concepts:
- Integer multiplication
- Digit extraction via integer division and modulo
- Four-digit range boundary check (1000 to 9999)
"""


def is_strontio(n: int) -> bool:
    """Check if 4-digit number n multiplied by 2 has matching tens and hundreds digits."""
    if n < 1000 or n > 9999:
        return False
    val = n * 2
    hundreds = (val // 100) % 10
    tens = (val // 10) % 10
    return hundreds == tens


def strontio_matching_digit(n: int) -> int | None:
    """Return the matching hundreds/tens digit in 2*n if n is a Strontio number, else None."""
    if not is_strontio(n):
        return None
    return ((n * 2) // 10) % 10


def strontio_numbers_in_range(start: int, end: int) -> list[int]:
    """Return all Strontio numbers within [start, end]."""
    lo = max(1000, start)
    hi = min(9999, end)
    return [x for x in range(lo, hi + 1) if is_strontio(x)]


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 83: Strontio Number Tests")
    print("=" * 50)

    test_cases = [
        (1386, True),
        (1221, True),
        (1000, True),
        (1111, True),
        (1234, False),
        (999, False),
        (10000, False),
    ]

    for num, expected in test_cases:
        assert is_strontio(num) == expected, f"Failed for {num}"

    assert strontio_matching_digit(1386) == 7
    assert strontio_matching_digit(1234) is None
    assert strontio_numbers_in_range(1000, 1056) == [1000, 1001, 1002, 1003, 1004, 1055, 1056]

    print("[PASS] All Strontio Number tests passed successfully!")
