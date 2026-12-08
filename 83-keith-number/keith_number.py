"""
Problem 83: Check Keith Number (Repfigit Number)
Difficulty: Beginner / Easy

Problem Statement:
A Keith Number is an n-digit number that appears in a sequence generated
using its own digits as the starting terms, where each subsequent term is
the sum of the previous n terms.
Example:
  197 (3 digits): 1, 9, 7 -> 17 -> 33 -> 57 -> 107 -> 197 -> True

Concepts:
- Fibonacci-like sequence generation
- Sliding window / queue recurrence
- Complete trajectory status inspection
"""


def keith_sequence_with_status(n: int) -> tuple[bool, list[int]]:
    """Return (is_keith, generated_sequence) stopping once term >= n."""
    if n < 10:
        return (False, [n] if n >= 0 else [])
    digits = [int(d) for d in str(n)]
    k = len(digits)
    seq = digits[:]
    while True:
        next_val = sum(seq[-k:])
        seq.append(next_val)
        if next_val == n:
            return (True, seq)
        if next_val > n:
            return (False, seq)


def is_keith_number(n: int) -> bool:
    """Check if n is a Keith Number."""
    return keith_sequence_with_status(n)[0]


def keith_numbers_up_to(limit: int) -> list[int]:
    """Return all Keith numbers in range [10, limit]."""
    return [x for x in range(10, limit + 1) if is_keith_number(x)]


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 83: Keith Number Tests")
    print("=" * 50)

    test_cases = [
        (14, True),
        (19, True),
        (197, True),
        (742, True),
        (15, False),
        (100, False),
    ]

    for num, expected in test_cases:
        assert is_keith_number(num) == expected, f"Failed for {num}"
    assert keith_numbers_up_to(100) == [14, 19, 28, 47, 61, 75]

    ok, trace = keith_sequence_with_status(197)
    assert ok is True and trace == [1, 9, 7, 17, 33, 57, 107, 197]

    print("[PASS] All Keith Number tests passed successfully!")
