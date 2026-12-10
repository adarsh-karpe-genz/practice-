"""
Problem 88: Check Mersenne Prime
Difficulty: Beginner / Easy

Problem Statement:
A Mersenne number is a number that is one less than a power of two: M_p = 2^p - 1.
If M_p is also prime, it is called a Mersenne Prime (this requires p to be prime).
Examples:
  3  = 2^2 - 1 (p=2 is prime, 3 is prime) -> True
  7  = 2^3 - 1 (p=3 is prime, 7 is prime) -> True
  31 = 2^5 - 1 (p=5 is prime, 31 is prime) -> True
  15 = 2^4 - 1 (not prime) -> False

Concepts:
- Power of two relationship (n + 1 is power of 2)
- Deterministic Lucas-Lehmer primality test
- Euclid-Euler theorem for even perfect numbers
"""

import math


def is_prime(n: int) -> bool:
    """Helper to check if n is prime."""
    if n < 2:
        return False
    for i in range(2, math.isqrt(n) + 1):
        if n % i == 0:
            return False
    return True


def is_mersenne_prime(n: int) -> bool:
    """Check if n is prime and of the form 2^p - 1 where p is also prime."""
    if not is_prime(n):
        return False
    target = n + 1
    if target <= 0 or (target & (target - 1)) != 0:
        return False
    p = target.bit_length() - 1
    return is_prime(p)


def lucas_lehmer_test(p: int) -> bool:
    """Deterministic Lucas-Lehmer primality test for 2^p - 1 (p must be prime >= 2)."""
    if not is_prime(p):
        return False
    if p == 2:
        return True
    s = 4
    m = (1 << p) - 1
    for _ in range(p - 2):
        s = (s * s - 2) % m
    return s == 0


def mersenne_primes_up_to_exponent(max_p: int) -> list[tuple[int, int]]:
    """Return list of (p, 2^p - 1) for all Mersenne primes with exponent p <= max_p."""
    return [(p, (1 << p) - 1) for p in range(2, max_p + 1) if lucas_lehmer_test(p)]


def euclid_euler_perfect_number(p: int) -> int | None:
    """Return even perfect number 2^(p-1) * (2^p - 1) if 2^p - 1 is Mersenne prime, else None."""
    if not lucas_lehmer_test(p):
        return None
    return (1 << (p - 1)) * ((1 << p) - 1)


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 88: Mersenne Prime Tests")
    print("=" * 50)

    test_cases = [
        (3, True),
        (7, True),
        (31, True),
        (127, True),
        (15, False),
        (5, False),
        (11, False),
    ]

    for num, expected in test_cases:
        assert is_mersenne_prime(num) == expected, f"Failed for {num}"
    assert lucas_lehmer_test(3) is True
    assert lucas_lehmer_test(5) is True
    assert lucas_lehmer_test(7) is True
    assert lucas_lehmer_test(11) is False

    assert mersenne_primes_up_to_exponent(13) == [(2, 3), (3, 7), (5, 31), (7, 127), (13, 8191)]
    assert euclid_euler_perfect_number(5) == 496
    assert euclid_euler_perfect_number(11) is None

    print("[PASS] All Mersenne Prime tests passed successfully!")
