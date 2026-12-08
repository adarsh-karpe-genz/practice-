"""
Problem 82: Check Keith Number
Difficulty: Beginner / Easy

Problem Statement:
A Keith number (or repfigit number) is an n-digit number that appears in a
Fibonacci-like sequence starting with its own digits, where each subsequent
term is the sum of the previous n terms.
Examples:
  19 (2 digits) -> Sequence: 1, 9, 10 (1+9), 19 (9+10) -> Contains 19 -> True
  14 (2 digits) -> Sequence: 1, 4, 5, 9, 14 -> True
  75 (2 digits) -> 7, 5, 12, 17, 29, 46, 75 -> True
  12 -> 1, 2, 3, 5, 8, 13 (> 12) -> False

Concepts:
- Sequence generation with rolling window of size k
- O(1) sliding-window sum update instead of reslicing sum(terms[-k:])
"""


def get_keith_sequence(n: int) -> list[int]:
    """Generate the sequence of numbers leading up to or exceeding n in Keith recurrence."""
    digits = [int(d) for d in str(abs(n))]
    k = len(digits)
    if k < 2 or n < 10:
        return digits
    seq = digits.copy()
    window_sum = sum(seq)
    idx = 0
    while seq[-1] < n:
        seq.append(window_sum)
        window_sum = window_sum * 2 - seq[idx]
        idx += 1
    return seq


def is_keith_number(n: int) -> bool:
    """Determine if n is a Keith number."""
    if n < 10:
        return False
    seq = get_keith_sequence(n)
    return seq[-1] == n


def keith_step_count(n: int) -> int | None:
    """Return number of generated terms beyond initial digits to hit n, or None if not Keith."""
    if n < 10:
        return None
    seq = get_keith_sequence(n)
    if seq[-1] != n:
        return None
    return len(seq) - len(str(n))


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 82: Keith Number Tests")
    print("=" * 50)

    test_cases = [
        (14, True),
        (19, True),
        (75, True),
        (197, True),
        (12, False),
        (25, False),
        (9, False),
    ]

    for num, expected in test_cases:
        assert is_keith_number(num) == expected, f"Failed for {num}"
    assert get_keith_sequence(14) == [1, 4, 5, 9, 14]
    assert keith_step_count(14) == 3
    assert keith_step_count(197) == 5
    assert keith_step_count(12) is None

    print("[PASS] All Keith Number tests passed successfully!")
