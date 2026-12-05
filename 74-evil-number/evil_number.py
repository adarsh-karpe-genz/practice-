"""
Problem 74: Check Evil Number
Difficulty: Beginner / Easy

Problem Statement:
An Evil number is a non-negative integer that has an EVEN number of 1s
in its binary expansion (e.g., 3 -> '11' -> two 1s -> Evil; 7 -> '111' -> Odious).

Concepts:
- Binary representation bin(n).count("1")
- Brian Kernighan's bit-clearing algorithm n &= (n - 1)
- Bitwise parity partitions
"""


def hamming_weight(n: int) -> int:
    """Count set bits (population count) using Brian Kernighan's O(set bits) loop."""
    count = 0
    while n > 0:
        n &= (n - 1)
        count += 1
    return count


def is_evil_number(n: int) -> bool:
    """Check if n has an even count of set bits (1s) in binary."""
    if n < 0:
        return False
    return hamming_weight(n) % 2 == 0


def is_odious_number(n: int) -> bool:
    """An Odious number has an odd number of 1s in its binary expansion (complement of Evil)."""
    if n < 0:
        return False
    return not is_evil_number(n)


def evil_numbers_up_to(limit: int) -> list[int]:
    """Return all Evil numbers up to limit."""
    return [x for x in range(limit + 1) if is_evil_number(x)]


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 74: Evil Number Tests")
    print("=" * 50)

    test_cases = [
        (3, True),
        (5, True),
        (6, True),
        (9, True),
        (0, True),
        (1, False),
        (2, False),
        (7, False),
        (15, True),
    ]

    for num, expected in test_cases:
        assert is_evil_number(num) == expected, f"Failed for {num}"
        assert is_odious_number(num) == (not expected)
        assert hamming_weight(num) == bin(num).count("1")
    assert evil_numbers_up_to(10) == [0, 3, 5, 6, 9, 10]

    print("[PASS] All Evil Number tests passed successfully!")
