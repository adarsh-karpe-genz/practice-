"""
Problem 81: Check Happy Number
Difficulty: Beginner / Easy

Problem Statement:
A Happy Number is a number which eventually reaches 1 when replaced by
the sum of the square of each digit repeatedly.
If the cycle repeats endlessly without reaching 1, it is an unhappy (sad) number.
Examples:
  19 -> 1^2 + 9^2 = 82 -> 8^2 + 2^2 = 68 -> 6^2 + 8^2 = 100 -> 1^2 + 0^2 + 0^2 = 1 -> True
  2  -> enters loop 4, 16, 37, 58, 89, 145, 42, 20, 4 -> False

Concepts:
- Hash set for cycle detection (seen numbers)
- Arithmetic digit-square sum without string casting
- Counting steps to happiness
"""


def sum_squared_digits(n: int) -> int:
    """Compute sum of squares of base-10 digits of n arithmetically."""
    total = 0
    while n > 0:
        d = n % 10
        total += d * d
        n //= 10
    return total


def is_happy_number(n: int) -> bool:
    """Determine if a number is happy using a set to detect cycles."""
    if n <= 0:
        return False
    seen = set()
    while n != 1 and n not in seen:
        seen.add(n)
        n = sum_squared_digits(n)
    return n == 1


def happy_steps_count(n: int) -> int | None:
    """Return number of iterations required to reach 1 if n is Happy, else None."""
    if n <= 0:
        return None
    seen = set()
    steps = 0
    while n != 1:
        if n in seen:
            return None
        seen.add(n)
        n = sum_squared_digits(n)
        steps += 1
    return steps


def happy_numbers_up_to(limit: int) -> list[int]:
    """Return all Happy numbers in range [1, limit]."""
    return [x for x in range(1, limit + 1) if is_happy_number(x)]


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 81: Happy Number Tests")
    print("=" * 50)

    test_cases = [
        (19, True),
        (7, True),
        (1, True),
        (2, False),
        (4, False),
        (20, False),
    ]

    for num, expected in test_cases:
        assert is_happy_number(num) == expected, f"Failed for {num}"

    assert happy_steps_count(1) == 0
    assert happy_steps_count(19) == 4
    assert happy_steps_count(2) is None
    assert happy_numbers_up_to(25) == [1, 7, 10, 13, 19, 23]

    print("[PASS] All Happy Number tests passed successfully!")
