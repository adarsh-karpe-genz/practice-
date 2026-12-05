"""
Problem 68: Check Automorphic Number
Difficulty: Beginner / Easy

Problem Statement:
An automorphic number (or circular number) is a number whose square ends
with the same digits as the number itself.
Examples:
  5  -> 5^2  = 25  (ends in 5)   -> True
  6  -> 6^2  = 36  (ends in 6)   -> True
  25 -> 25^2 = 625 (ends in 25)  -> True
  7  -> 7^2  = 49  (ends in 9)   -> False

Concepts:
- Square computation
- String endswith() vs modular base-10 arithmetic check
"""


def is_automorphic(n: int) -> bool:
    """Determine if a non-negative integer is an automorphic number."""
    if n < 0:
        return False
    square = n * n
    return str(square).endswith(str(n))


def is_automorphic_math(n: int) -> bool:
    """Check automorphic property purely via modular arithmetic without string casting."""
    if n < 0:
        return False
    if n == 0:
        return True
    sq = n * n
    temp = n
    modulus = 1
    while temp > 0:
        modulus *= 10
        temp //= 10
    return (sq % modulus) == n


def automorphic_numbers_up_to(limit: int) -> list[int]:
    """Return all automorphic numbers in [0, limit]."""
    return [x for x in range(limit + 1) if is_automorphic(x)]


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 68: Automorphic Number Tests")
    print("=" * 50)

    test_cases = [
        (5, True),
        (6, True),
        (25, True),
        (76, True),
        (7, False),
        (10, False),
        (0, True),
        (1, True),
    ]

    for num, expected in test_cases:
        assert is_automorphic(num) == expected, f"Failed for {num}"
        assert is_automorphic_math(num) == expected, f"Math check failed for {num}"
    assert automorphic_numbers_up_to(100) == [0, 1, 5, 6, 25, 76]

    print("[PASS] All Automorphic Number tests passed successfully!")
