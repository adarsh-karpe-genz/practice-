"""
Problem 62: Sum of First N Natural Numbers
Difficulty: Beginner / Easy

Problem Statement:
Given a positive integer N, calculate the sum of all natural numbers from 1 to N.
Formula: N * (N + 1) // 2
Example: N = 5 -> 1 + 2 + 3 + 4 + 5 = 15

Concepts:
- Gauss formula O(1) time
- Sum of squares and sum of cubes formulas
- Parity split (odd vs even natural sums)
"""


def sum_natural_formula(n: int) -> int:
    """Calculate sum of 1 to n using formula O(1)."""
    if n < 1:
        return 0
    return n * (n + 1) // 2


def sum_natural_loop(n: int) -> int:
    """Calculate sum using loop O(N)."""
    return sum(range(1, n + 1))


def sum_squares_natural(n: int) -> int:
    """Return sum of squares 1^2 + 2^2 + ... + n^2 = n(n+1)(2n+1)/6."""
    return n * (n + 1) * (2 * n + 1) // 6


def sum_cubes_natural(n: int) -> int:
    """Return sum of cubes 1^3 + 2^3 + ... + n^3 = (n(n+1)/2)^2."""
    s = n * (n + 1) // 2
    return s * s


def sum_even_and_odd_naturals(n: int) -> tuple[int, int]:
    """
    Return (sum_of_evens, sum_of_odds) in [1, n] in O(1) time.
    Note: sum of first k odd numbers is k^2; sum of first m even numbers is m*(m+1).
    """
    if n < 1:
        return (0, 0)
    even_count = n // 2
    odd_count = (n + 1) // 2
    even_sum = even_count * (even_count + 1)
    odd_sum = odd_count * odd_count
    return (even_sum, odd_sum)


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 62: Sum of Natural Numbers Tests")
    print("=" * 50)

    test_cases = [1, 5, 10, 100, 1000]

    for n in test_cases:
        r1 = sum_natural_formula(n)
        r2 = sum_natural_loop(n)
        assert r1 == r2
        e_sum, o_sum = sum_even_and_odd_naturals(n)
        assert e_sum + o_sum == r1

    assert sum_natural_formula(5) == 15
    assert sum_natural_formula(10) == 55
    assert sum_natural_formula(100) == 5050
    assert sum_squares_natural(3) == 14
    assert sum_cubes_natural(3) == 36
    assert sum_even_and_odd_naturals(6) == (12, 9)  # evens: 2+4+6=12, odds: 1+3+5=9

    print("[PASS] All Sum of Natural Numbers tests passed successfully!")
