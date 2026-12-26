"""
Problem 128: Powerful Number Checker
A positive integer n is powerful if for every prime factor p of n, p^2 also divides n.
Every powerful number can be uniquely written as n = a^2 * b^3 where b is square-free.
"""

from math import gcd


def is_powerful(n: int) -> bool:
    """Check if n is a powerful number."""
    if n <= 0:
        return False
    if n == 1:
        return True

    d = 2
    temp = n
    while d * d <= temp:
        if temp % d == 0:
            count = 0
            while temp % d == 0:
                count += 1
                temp //= d
            if count < 2:
                return False
        d += 1
    if temp > 1:
        return False
    return True


def powerful_numbers(limit: int) -> list[int]:
    """Return all powerful numbers up to limit."""
    return [i for i in range(1, limit + 1) if is_powerful(i)]


def powerful_prime_factors(n: int) -> dict[int, int] | None:
    """Return prime factors and exponents if n is powerful, else None."""
    if not is_powerful(n):
        return None
    factors = {}
    temp = n
    d = 2
    while d * d <= temp:
        if temp % d == 0:
            count = 0
            while temp % d == 0:
                count += 1
                temp //= d
            factors[d] = count
        d += 1
    if temp > 1:
        factors[temp] = 1
    return factors


def powerful_a2_b3_decomposition(n: int) -> tuple[int, int] | None:
    """
    Express powerful number n in unique form (a, b) such that n == a^2 * b^3
    with square-free b, or return None if n is not powerful.
    """
    factors = powerful_prime_factors(n)
    if factors is None:
        return None
    a, b = 1, 1
    for p, exp in factors.items():
        if exp % 2 == 1:
            b *= p
            a *= p ** ((exp - 3) // 2)
        else:
            a *= p ** (exp // 2)
    return (a, b)


def is_achilles_number(n: int) -> bool:
    """
    An Achilles number is a powerful number that is NOT a perfect power
    (i.e. gcd of all prime exponents equals 1). Examples: 72, 108, 200.
    """
    factors = powerful_prime_factors(n)
    if not factors:
        return False
    exp_gcd = 0
    for exp in factors.values():
        exp_gcd = gcd(exp_gcd, exp)
    return exp_gcd == 1


if __name__ == "__main__":
    assert is_powerful(1) is True
    assert is_powerful(4) is True
    assert is_powerful(8) is True
    assert is_powerful(9) is True
    assert is_powerful(12) is False
    assert is_powerful(16) is True
    assert is_powerful(36) is True
    assert powerful_numbers(36) == [1, 4, 8, 9, 16, 25, 27, 32, 36]
    assert powerful_prime_factors(72) == {2: 3, 3: 2}
    assert powerful_prime_factors(12) is None

    assert powerful_a2_b3_decomposition(72) == (3, 2)
    assert powerful_a2_b3_decomposition(36) == (6, 1)
    assert is_achilles_number(72) is True
    assert is_achilles_number(108) is True
    assert is_achilles_number(36) is False  # 6^2 is a perfect power

    print("[PASS] Problem 128: powerful number passed all tests.")
