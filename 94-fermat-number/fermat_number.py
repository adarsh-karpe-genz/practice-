"""
Problem 94: Check Fermat Number
Difficulty: Beginner / Easy

Problem Statement:
A Fermat number is a positive integer of the form:
  F_n = 2^(2^n) + 1, where n >= 0.
First few Fermat numbers: 3, 5, 17, 257, 65537, ...

Concepts:
- Double exponentiation: (1 << (1 << n)) + 1
- Goldbach's theorem: product(F_0 .. F_{n-1}) == F_n - 2 (implies pairwise coprimality)
"""

from math import prod


def is_fermat_number(val: int) -> bool:
    """Check if val is of the form 2^(2^n) + 1 for n >= 0."""
    return get_fermat_index(val) is not None


def fermat_sequence(count: int) -> list[int]:
    """Generate first count Fermat numbers F_n = 2^(2^n) + 1 starting from n=0."""
    return [(1 << (1 << n)) + 1 for n in range(count)]


def get_fermat_index(val: int) -> int | None:
    """Return n such that val = 2^(2^n) + 1, or None if not a Fermat number."""
    if val < 3:
        return None
    temp = val - 1
    if (temp & (temp - 1)) != 0:
        return None
    power_of_two = temp.bit_length() - 1
    if power_of_two <= 0 or (power_of_two & (power_of_two - 1)) != 0:
        return None
    return power_of_two.bit_length() - 1


def verify_goldbach_fermat_identity(n: int) -> bool:
    """
    Verify Goldbach's identity for n >= 1:
    F_0 * F_1 * ... * F_{n-1} == F_n - 2.
    """
    if n < 1:
        return False
    seq = fermat_sequence(n + 1)
    return prod(seq[:n]) == seq[n] - 2


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 94: Fermat Number Tests")
    print("=" * 50)

    test_cases = [
        (3, True),
        (5, True),
        (17, True),
        (257, True),
        (65537, True),
        (9, False),
        (10, False),
        (33, False),
    ]

    for num, expected in test_cases:
        assert is_fermat_number(num) == expected, f"Failed for {num}"
    assert fermat_sequence(5) == [3, 5, 17, 257, 65537]
    assert get_fermat_index(257) == 3
    assert get_fermat_index(33) is None
    for k in range(1, 6):
        assert verify_goldbach_fermat_identity(k) is True

    print("[PASS] All Fermat Number tests passed successfully!")
