"""
Problem 79: Check Fascinating Number
Difficulty: Beginner / Easy

Problem Statement:
When a number (3 digits or more) is multiplied by 2 and 3, and the results
are concatenated with the original number (n + str(n*2) + str(n*3)),
if the resulting concatenated string contains all digits from 1 to 9 exactly once,
then it is called a Fascinating Number.
Examples:
  192 -> 192 * 2 = 384, 192 * 3 = 576 -> Concatenated: "192384576" -> True
  219 -> 219 * 2 = 438, 219 * 3 = 657 -> Concatenated: "219438657" -> True

Concepts:
- Number multiplication and string concatenation
- Bitmask digit tracking without sorting
"""


def is_fascinating(n: int) -> bool:
    """Check if n is a fascinating number."""
    if n < 100:
        return False
    concat_str = f"{n}{n * 2}{n * 3}"
    return "".join(sorted(concat_str)) == "123456789"


def is_fascinating_bitmask(n: int) -> bool:
    """Verify digits 1..9 appear exactly once using an integer 9-bit mask."""
    if n < 100:
        return False
    mask = 0
    total_digits = 0
    for val in (n, n * 2, n * 3):
        temp = val
        while temp > 0:
            d = temp % 10
            if d == 0:
                return False
            bit = 1 << (d - 1)
            if mask & bit:
                return False
            mask |= bit
            total_digits += 1
            temp //= 10
    return total_digits == 9 and mask == (1 << 9) - 1


def fascinating_numbers_in_range(start: int, end: int) -> list[int]:
    """Return all Fascinating numbers in [start, end]."""
    return [x for x in range(start, end + 1) if is_fascinating_bitmask(x)]


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 79: Fascinating Number Tests")
    print("=" * 50)

    test_cases = [
        (192, True),
        (219, True),
        (273, True),
        (327, True),
        (100, False),
        (123, False),
        (85, False),
    ]

    for num, expected in test_cases:
        assert is_fascinating(num) == expected, f"Failed for {num}"
        assert is_fascinating_bitmask(num) == expected, f"Bitmask failed for {num}"
    assert fascinating_numbers_in_range(100, 300) == [192, 219, 273]

    print("[PASS] All Fascinating Number tests passed successfully!")
