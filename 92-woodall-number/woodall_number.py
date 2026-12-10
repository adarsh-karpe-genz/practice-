"""
Problem 92: Check Woodall Number
Difficulty: Beginner / Easy

Problem Statement:
A Woodall number (or Cullen number of second kind) is any natural number of the form:
  W_n = n * 2^n - 1, where n >= 1.
First few Woodall numbers: 1, 7, 23, 63, 159, ...

Concepts:
- Sequence generation formula n * (1 << n) - 1
- Index inversion and Woodall prime identification (W_2=7, W_3=23, W_6=383)
"""

import math


def is_woodall_number(val: int) -> bool:
    """Check if val is of the form n * 2^n - 1 for n >= 1."""
    return get_woodall_index(val) is not None


def woodall_sequence(count: int) -> list[int]:
    """Generate first count Woodall numbers n * 2^n - 1 starting from n=1."""
    return [n * (1 << n) - 1 for n in range(1, count + 1)]


def get_woodall_index(w: int) -> int | None:
    """Return n such that w = n * 2^n - 1, or None if not a Woodall number."""
    if w < 1:
        return None
    n = 1
    while True:
        val = n * (1 << n) - 1
        if val == w:
            return n
        if val > w:
            return None
        n += 1


def is_woodall_prime(n: int) -> bool:
    """Check whether the n-th Woodall number W_n = n * 2^n - 1 is prime."""
    if n < 2:
        return False
    w = n * (1 << n) - 1
    for d in range(2, math.isqrt(w) + 1):
        if w % d == 0:
            return False
    return True


def woodall_primes_up_to_index(max_n: int) -> list[tuple[int, int]]:
    """Return (n, W_n) pairs for all prime Woodall numbers with 1 <= n <= max_n."""
    return [(n, n * (1 << n) - 1) for n in range(1, max_n + 1) if is_woodall_prime(n)]


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 92: Woodall Number Tests")
    print("=" * 50)

    test_cases = [
        (1, True),
        (7, True),
        (23, True),
        (63, True),
        (159, True),
        (2, False),
        (10, False),
        (20, False),
    ]

    for num, expected in test_cases:
        assert is_woodall_number(num) == expected, f"Failed for {num}"
    assert woodall_sequence(4) == [1, 7, 23, 63]
    assert get_woodall_index(23) == 3
    assert get_woodall_index(20) is None
    assert woodall_primes_up_to_index(7) == [(2, 7), (3, 23), (6, 383)]

    print("[PASS] All Woodall Number tests passed successfully!")
