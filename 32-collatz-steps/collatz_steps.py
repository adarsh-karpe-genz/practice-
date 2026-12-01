"""
Problem 32: Collatz Conjecture - Count Steps to Reach 1
Difficulty: Beginner / Easy

Problem Statement:
The Collatz Conjecture says that for any positive integer N:
- If N is even: divide by 2
- If N is odd: multiply by 3 and add 1
Keep applying these rules until N becomes 1. Count the number of steps.
Example: N = 6 -> 6 -> 3 -> 10 -> 5 -> 16 -> 8 -> 4 -> 2 -> 1 (8 steps)

Concepts:
- While loop with conditional branching
- Even/odd check with modulo
- Memoized stopping-time search
"""

def collatz_steps(n: int) -> int:
    """Count steps to reach 1 using Collatz rules."""
    if n <= 0:
        raise ValueError("Input must be a positive integer.")

    steps = 0
    while n != 1:
        if n % 2 == 0:
            n = n // 2
        else:
            n = 3 * n + 1
        steps += 1
    return steps


def collatz_trajectory_and_peak(n: int) -> tuple[list[int], int]:
    """Return the entire Collatz sequence path and the maximum peak value reached."""
    if n < 1:
        raise ValueError("N must be a positive integer")
    path = [n]
    curr = n
    while curr != 1:
        curr = curr // 2 if curr % 2 == 0 else 3 * curr + 1
        path.append(curr)
    return path, max(path)


def longest_collatz_under(limit: int) -> tuple[int, int]:
    """
    Find (starting_number, steps) with maximum stopping time for 1 <= n < limit
    using memoized dynamic programming.
    """
    if limit <= 1:
        raise ValueError("Limit must be greater than 1.")
    memo = {1: 0}
    best_n, best_steps = 1, 0

    for start in range(2, limit):
        curr = start
        path = []
        while curr not in memo:
            path.append(curr)
            curr = curr // 2 if curr % 2 == 0 else 3 * curr + 1
        steps = memo[curr]
        for node in reversed(path):
            steps += 1
            memo[node] = steps
        if memo[start] > best_steps:
            best_steps = memo[start]
            best_n = start

    return best_n, best_steps


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 32: Collatz Steps Tests")
    print("=" * 50)

    test_cases = [
        (1, 0),
        (6, 8),
        (27, 111),
        (2, 1),
        (4, 2),
        (16, 4),
    ]

    for n, expected in test_cases:
        res = collatz_steps(n)
        assert res == expected, f"Failed for N={n}"
    traj, peak = collatz_trajectory_and_peak(6)
    assert traj == [6, 3, 10, 5, 16, 8, 4, 2, 1]
    assert peak == 16

    # Under 10, n=9 has longest trajectory (19 steps)
    assert longest_collatz_under(10) == (9, 19)
    assert longest_collatz_under(28) == (27, 111)

    print("[PASS] All Collatz Steps tests passed successfully!")
