"""
Problem 99: Check and Calculate Motzkin Numbers
Difficulty: Beginner / Easy

Problem Statement:
The n-th Motzkin number is the number of different ways of drawing non-intersecting
chords between n points on a circle.
First few Motzkin numbers: 1, 1, 2, 4, 9, 21, 51, 127, 323, 835, ...

Concepts:
- O(n^2) quadratic convolution DP
- O(n) linear recurrence: M(n) = ((2n + 1) * M(n-1) + (3n - 3) * M(n-2)) // (n + 2)
"""


def get_motzkin_number(n: int) -> int:
    """Calculate the n-th Motzkin number using dynamic programming."""
    if n < 0:
        raise ValueError("n must be non-negative")
    if n in (0, 1):
        return 1

    dp = [0] * (n + 1)
    dp[0] = 1
    dp[1] = 1

    for i in range(2, n + 1):
        dp[i] = dp[i - 1]
        for k in range(i - 1):
            dp[i] += dp[k] * dp[i - 2 - k]

    return dp[n]


def get_motzkin_linear(n: int) -> int:
    """
    Compute the n-th Motzkin number in O(n) time and O(1) space via:
    (n + 2) * M(n) = (2n + 1) * M(n - 1) + 3 * (n - 1) * M(n - 2).
    """
    if n < 0:
        raise ValueError("n must be non-negative")
    if n in (0, 1):
        return 1
    m0, m1 = 1, 1
    for i in range(2, n + 1):
        nxt = ((2 * i + 1) * m1 + 3 * (i - 1) * m0) // (i + 2)
        m0, m1 = m1, nxt
    return m1


def is_motzkin_number(val: int) -> bool:
    """Check if val belongs to the Motzkin sequence."""
    if val < 1:
        return False
    n = 0
    while True:
        m = get_motzkin_linear(n)
        if m == val:
            return True
        if m > val:
            return False
        n += 1


def motzkin_sequence(count: int) -> list[int]:
    """Generate first count Motzkin numbers starting from M(0)."""
    return [get_motzkin_linear(i) for i in range(count)]


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 99: Motzkin Number Tests")
    print("=" * 50)

    test_cases = [
        (0, 1),
        (1, 1),
        (2, 2),
        (3, 4),
        (4, 9),
        (5, 21),
        (6, 51),
        (7, 127),
    ]

    for n, expected in test_cases:
        assert get_motzkin_number(n) == expected
        assert get_motzkin_linear(n) == expected
        assert is_motzkin_number(expected) is True

    assert is_motzkin_number(3) is False
    assert is_motzkin_number(10) is False
    assert motzkin_sequence(8) == [1, 1, 2, 4, 9, 21, 51, 127]

    print("[PASS] All Motzkin Number tests passed successfully!")
