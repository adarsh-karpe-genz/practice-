"""
Problem 89: Check Smith Number
Difficulty: Beginner / Easy

Problem Statement:
A Smith Number is a composite number whose sum of digits is equal to the sum
of digits of all its prime factors (with multiplicity).
Examples:
  666 -> Sum of digits: 18; factors 2 * 3 * 3 * 37 -> 2 + 3 + 3 + (3 + 7) = 18 -> True
  4   -> Factors 2 * 2 -> 2 + 2 = 4 -> True
  13  -> Prime -> False

Concepts:
- Prime factorization with multiplicity
- Sum of digits helper function
- Smith brothers (consecutive Smith pairs like 728, 729)
"""


def sum_digits(n: int) -> int:
    """Helper to return sum of digits of n."""
    total = 0
    n = abs(n)
    while n > 0:
        total += n % 10
        n //= 10
    return total


def prime_factors(n: int) -> list[int]:
    """Return list of prime factors of n with multiplicity."""
    factors = []
    d = 2
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return factors


def is_smith_number(n: int) -> bool:
    """Check if composite number n is a Smith number."""
    if n <= 3:
        return False
    factors = prime_factors(n)
    if len(factors) <= 1:
        return False
    return sum_digits(n) == sum(sum_digits(f) for f in factors)


def smith_factorization_details(n: int) -> tuple[int, list[int], int]:
    """Return (sum of digits of n, prime factors, sum of digits of factors)."""
    factors = prime_factors(n)
    return sum_digits(n), factors, sum(sum_digits(f) for f in factors)


def find_smith_brothers(start: int, end: int) -> list[tuple[int, int]]:
    """Find consecutive pairs (n, n + 1) in [start, end] where both are Smith numbers."""
    brothers = []
    prev_is_smith = is_smith_number(start)
    for x in range(start + 1, end + 1):
        curr_is_smith = is_smith_number(x)
        if prev_is_smith and curr_is_smith:
            brothers.append((x - 1, x))
        prev_is_smith = curr_is_smith
    return brothers


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 89: Smith Number Tests")
    print("=" * 50)

    test_cases = [
        (4, True),
        (22, True),
        (27, True),
        (666, True),
        (13, False),
        (10, False),
        (1, False),
    ]

    for num, expected in test_cases:
        assert is_smith_number(num) == expected, f"Failed for {num}"

    s_orig, facs, s_fac = smith_factorization_details(666)
    assert s_orig == 18 and facs == [2, 3, 3, 37] and s_fac == 18
    assert find_smith_brothers(700, 750) == [(728, 729)]

    print("[PASS] All Smith Number tests passed successfully!")
