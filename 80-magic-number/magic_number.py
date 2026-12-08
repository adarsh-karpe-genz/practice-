"""
Problem 80: Check Magic Number
Difficulty: Beginner / Easy

Problem Statement:
A number is said to be a Magic Number if the recursive sum of its digits
(repeatedly adding the digits until a single-digit number is obtained) is equal to 1.
Examples:
  19  -> 1 + 9 = 10 -> 1 + 0 = 1 -> True (Magic Number)
  1234 -> 1 + 2 + 3 + 4 = 10 -> 1 + 0 = 1 -> True (Magic Number)
  55  -> 5 + 5 = 10 -> 1 + 0 = 1 -> True (Magic Number)
  12  -> 1 + 2 = 3 != 1 -> False

Concepts:
- Digital root / recursive digit sum
- O(1) Modulo 9 equivalence: digital_root(n) == 1 iff n > 0 and n % 9 == 1
- Additive persistence tracking
"""


def is_magic_number(n: int) -> bool:
    """Check if recursive digit sum of n equals 1."""
    if n <= 0:
        return False

    while n > 9:
        total = 0
        while n > 0:
            total += n % 10
            n //= 10
        n = total

    return n == 1


def is_magic_number_o1(n: int) -> bool:
    """Check Magic number property in O(1) time via modulo 9 invariance."""
    return n > 0 and n % 9 == 1


def additive_persistence(n: int) -> int:
    """Count number of digit-sum steps required to reach a single-digit number."""
    if n < 0:
        raise ValueError("Input must be non-negative.")
    steps = 0
    while n > 9:
        total = 0
        while n > 0:
            total += n % 10
            n //= 10
        n = total
        steps += 1
    return steps


def magic_numbers_in_range(start: int, end: int) -> list[int]:
    """Return all Magic numbers within [start, end]."""
    return [x for x in range(max(1, start), end + 1) if is_magic_number_o1(x)]


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 80: Magic Number Tests")
    print("=" * 50)

    test_cases = [
        (19, True),
        (1234, True),
        (55, True),
        (28, True),
        (1, True),
        (10, True),
        (12, False),
        (100, True),
        (0, False),
    ]

    for num, expected in test_cases:
        assert is_magic_number(num) == expected, f"Failed for {num}"
        assert is_magic_number_o1(num) == expected, f"O(1) failed for {num}"

    assert additive_persistence(19) == 2
    assert additive_persistence(199) == 3  # 199 -> 19 -> 10 -> 1
    assert magic_numbers_in_range(1, 30) == [1, 10, 19, 28]

    print("[PASS] All Magic Number tests passed successfully!")
