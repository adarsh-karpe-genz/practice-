"""
Problem 95: Calculate and Check Bell Numbers
Difficulty: Beginner / Easy

Problem Statement:
The n-th Bell number, B_n, is the number of partitions of a set of size n.
First few Bell numbers: 1, 1, 2, 5, 15, 52, ...

Concepts:
- Bell Triangle 2D dynamic programming
- Stirling numbers of the second kind identity: B_n = sum_{k=0}^n S(n, k)
"""


def get_bell_number(n: int) -> int:
    """Calculate the n-th Bell number using Bell Triangle."""
    if n < 0:
        raise ValueError("n must be non-negative")
    if n in (0, 1):
        return 1

    bell = [[0 for _ in range(n + 1)] for _ in range(n + 1)]
    bell[0][0] = 1

    for i in range(1, n + 1):
        bell[i][0] = bell[i - 1][i - 1]
        for j in range(1, i + 1):
            bell[i][j] = bell[i - 1][j - 1] + bell[i][j - 1]

    return bell[n][0]


def is_bell_number(val: int) -> bool:
    """Check if val is a Bell number."""
    if val < 1:
        return False
    n = 0
    while True:
        b = get_bell_number(n)
        if b == val:
            return True
        if b > val:
            return False
        n += 1


def bell_triangle_row(n: int) -> list[int]:
    """Return the nth row of Bell's triangle (Aitken's array)."""
    if n <= 0:
        return [1]
    row = [1]
    for _ in range(n):
        next_row = [row[-1]]
        for val in row:
            next_row.append(next_row[-1] + val)
        row = next_row
    return row


def stirling_second_kind(n: int, k: int) -> int:
    """Compute Stirling number of the second kind S(n, k) via DP."""
    if k < 0 or k > n:
        return 0
    if n == k or k == 1:
        return 1
    if k == 0:
        return 0
    dp = [[0] * (k + 1) for _ in range(n + 1)]
    dp[0][0] = 1
    for i in range(1, n + 1):
        for j in range(1, min(i, k) + 1):
            dp[i][j] = j * dp[i - 1][j] + dp[i - 1][j - 1]
    return dp[n][k]


def bell_via_stirling(n: int) -> int:
    """Compute B(n) by summing Stirling numbers of the second kind S(n, 0..n)."""
    if n < 0:
        raise ValueError("n must be non-negative")
    return sum(stirling_second_kind(n, k) for k in range(n + 1))


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 95: Bell Number Tests")
    print("=" * 50)

    test_cases = [
        (0, 1),
        (1, 1),
        (2, 2),
        (3, 5),
        (4, 15),
        (5, 52),
    ]

    for n, expected in test_cases:
        assert get_bell_number(n) == expected
        assert bell_via_stirling(n) == expected
        assert is_bell_number(expected) is True

    assert is_bell_number(3) is False
    assert is_bell_number(10) is False
    assert bell_triangle_row(3) == [5, 7, 10, 15]
    assert bell_triangle_row(0) == [1]

    print("[PASS] All Bell Number tests passed successfully!")
