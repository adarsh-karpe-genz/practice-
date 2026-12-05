"""
Problem 73: Check Trimorphic Number
Difficulty: Beginner / Easy

Problem Statement:
A number is called a Trimorphic Number if its cube ends with the number itself.
Examples:
  4  -> 4^3  = 64   (ends in 4)   -> True (Trimorphic)
  5  -> 5^3  = 125  (ends in 5)   -> True (Trimorphic)
  24 -> 24^3 = 13824 (ends in 24) -> True (Trimorphic)
  3  -> 3^3  = 27   (ends in 7)   -> False

Concepts:
- Number cubing (n ** 3)
- String suffix checking vs modular power-of-10 arithmetic
"""


def is_trimorphic(n: int) -> bool:
    """Check if n^3 ends with n."""
    if n < 0:
        return False
    cube = n ** 3
    return str(cube).endswith(str(n))


def is_trimorphic_math(n: int) -> bool:
    """Check Trimorphic property via modulo 10^digits without string casting."""
    if n < 0:
        return False
    if n == 0:
        return True
    modulus = 1
    temp = n
    while temp > 0:
        modulus *= 10
        temp //= 10
    return ((n * n * n) % modulus) == n


def trimorphic_numbers_up_to(limit: int) -> list[int]:
    """Return all Trimorphic numbers up to limit."""
    return [x for x in range(limit + 1) if is_trimorphic_math(x)]


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 73: Trimorphic Number Tests")
    print("=" * 50)

    test_cases = [
        (4, True),
        (5, True),
        (24, True),
        (25, True),
        (49, True),
        (3, False),
        (7, False),
        (0, True),
        (1, True),
    ]

    for num, expected in test_cases:
        assert is_trimorphic(num) == expected, f"Failed for {num}"
        assert is_trimorphic_math(num) == expected, f"Math check failed for {num}"
    assert trimorphic_numbers_up_to(100) == [0, 1, 4, 5, 6, 9, 24, 25, 49, 51, 75, 76, 99]

    print("[PASS] All Trimorphic Number tests passed successfully!")
