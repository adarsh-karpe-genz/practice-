"""
Problem 81: Check Fascinating Number
Difficulty: Beginner / Easy

Problem Statement:
A Fascinating Number is a 3-digit or larger integer whose concatenation
with n*2 and n*3 contains all digits from 1 to 9 exactly once.
Examples:
  192 -> "192" + "384" + "576" = "192384576" -> True
  219 -> "219" + "438" + "657" = "219438657" -> True

Concepts:
- String concatenation of multiples
- Frequency checking of characters '1' through '9'
- Enumeration of all 3-digit fascinating numbers
"""


def is_fascinating(n: int) -> bool:
    """Check if n multiplied by 1, 2, 3 concatenated contains digits 1-9 once."""
    if n < 100:
        return False
    concat_str = str(n) + str(n * 2) + str(n * 3)
    return "".join(sorted(concat_str)) == "123456789"


def is_fascinating_detailed(n: int) -> tuple[bool, str]:
    """Check if n is fascinating and return the concatenated string representation."""
    if n < 100:
        return False, ""
    cat = f"{n}{n * 2}{n * 3}"
    return (len(cat) == 9 and set(cat) == set("123456789")), cat


def all_three_digit_fascinating_numbers() -> list[int]:
    """Find every 3-digit fascinating number in [100, 999]."""
    return [x for x in range(100, 1000) if is_fascinating(x)]


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 81: Fascinating Number Tests")
    print("=" * 50)

    test_cases = [
        (192, True),
        (219, True),
        (273, True),
        (327, True),
        (100, False),
        (853, False),
    ]

    for num, expected in test_cases:
        assert is_fascinating(num) == expected, f"Failed for {num}"
        assert is_fascinating_detailed(num)[0] == expected

    assert all_three_digit_fascinating_numbers() == [192, 219, 273, 327]

    print("[PASS] All Fascinating Number tests passed successfully!")
