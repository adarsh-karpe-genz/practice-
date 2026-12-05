"""
Problem 69: Check Spy Number
Difficulty: Beginner / Easy

Problem Statement:
A number is called a Spy Number if the sum of all its digits is equal
to the product of all its digits.
Examples:
  1124 -> Sum: 1 + 1 + 2 + 4 = 8, Product: 1 * 1 * 2 * 4 = 8 -> True (Spy Number)
  123  -> Sum: 1 + 2 + 3 = 6, Product: 1 * 2 * 3 = 6 -> True (Spy Number)
  124  -> Sum: 1 + 2 + 4 = 7, Product: 1 * 2 * 4 = 8 -> False

Concepts:
- Modulo % and integer division // for digit extraction
- Running accumulator for sum and product
"""


def digit_sum_and_product(n: int) -> tuple[int, int]:
    """Extract (digit_sum, digit_product) for non-negative integer n."""
    if n == 0:
        return (0, 0)
    temp = abs(n)
    d_sum = 0
    d_prod = 1
    while temp > 0:
        digit = temp % 10
        d_sum += digit
        d_prod *= digit
        temp //= 10
    return (d_sum, d_prod)


def is_spy_number(n: int) -> bool:
    """Check if the sum of digits of n equals the product of digits."""
    if n < 0:
        return False
    d_sum, d_prod = digit_sum_and_product(n)
    return d_sum == d_prod


def spy_numbers_in_range(start: int, end: int) -> list[int]:
    """Return all Spy numbers within the range [start, end]."""
    return [x for x in range(start, end + 1) if is_spy_number(x)]


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 69: Spy Number Tests")
    print("=" * 50)

    test_cases = [
        (1124, True),
        (123, True),
        (22, True),
        (124, False),
        (132, True),
        (7, True),
        (0, True),
    ]

    for num, expected in test_cases:
        assert is_spy_number(num) == expected, f"Failed for {num}"
    assert spy_numbers_in_range(100, 150) == [123, 132]
    assert digit_sum_and_product(1124) == (8, 8)
    assert spy_numbers_in_range(1100, 1150) == [1124, 1142]

    print("[PASS] All Spy Number tests passed successfully!")
