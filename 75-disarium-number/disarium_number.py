"""
Problem 75: Check Disarium Number
Difficulty: Beginner / Easy

Problem Statement:
A number is called a Disarium Number if the sum of its digits powered with
their respective positions (1-indexed from left to right) is equal to the number itself.
Examples:
  89  -> 8^1 + 9^2 = 8 + 81 = 89 -> True (Disarium)
  135 -> 1^1 + 3^2 + 5^3 = 1 + 9 + 125 = 135 -> True (Disarium)
  175 -> 1^1 + 7^2 + 5^3 = 1 + 49 + 125 = 175 -> True (Disarium)
  80  -> 8^1 + 0^2 = 8 != 80 -> False

Concepts:
- Positional digit exponentiation via string enumerate or arithmetic reverse scan
"""


def is_disarium(n: int) -> bool:
    """Check if the sum of digits raised to their 1-based positions equals n."""
    if n < 0:
        return False
    s = str(n)
    total = sum(int(digit) ** pos for pos, digit in enumerate(s, start=1))
    return total == n


def is_disarium_math(n: int) -> bool:
    """Check Disarium property purely arithmetically without string conversion."""
    if n < 0:
        return False
    if n == 0:
        return True
    digits_count = 0
    temp = n
    while temp > 0:
        digits_count += 1
        temp //= 10

    total = 0
    temp = n
    pos = digits_count
    while temp > 0:
        digit = temp % 10
        total += digit ** pos
        pos -= 1
        temp //= 10
    return total == n


def disarium_numbers_up_to(limit: int) -> list[int]:
    """Return all Disarium numbers up to limit."""
    return [x for x in range(1, limit + 1) if is_disarium_math(x)]


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 75: Disarium Number Tests")
    print("=" * 50)

    test_cases = [
        (89, True),
        (135, True),
        (175, True),
        (518, True),
        (1, True),
        (80, False),
        (100, False),
    ]

    for num, expected in test_cases:
        assert is_disarium(num) == expected, f"Failed for {num}"
        assert is_disarium_math(num) == expected, f"Math check failed for {num}"
    assert disarium_numbers_up_to(100) == [1, 2, 3, 4, 5, 6, 7, 8, 9, 89]

    print("[PASS] All Disarium Number tests passed successfully!")
