"""
Problem 127: Quintic Number Checker and Generator
A quintic number (or fifth power) is an integer of the form n = k^5 for some integer k.
Includes arbitrary-precision binary search fifth-root extraction and Faulhaber fifth-power sum.
"""


def quintic_root(n: int) -> int | None:
    """
    Return integer k such that k^5 == n using exact integer binary search
    (avoids IEEE-754 float precision limits for arbitrarily large integers).
    """
    if n == 0:
        return 0
    sign = -1 if n < 0 else 1
    target = abs(n)
    lo, hi = 1, 1
    while hi ** 5 < target:
        hi *= 2
    while lo <= hi:
        mid = (lo + hi) // 2
        val = mid ** 5
        if val == target:
            return sign * mid
        if val < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return None


def is_quintic(n: int) -> bool:
    """Check if n is a quintic number (fifth power)."""
    return quintic_root(n) is not None


def quintic_range(count: int) -> list[int]:
    """Return the first count quintic numbers starting from 1."""
    return [i ** 5 for i in range(1, count + 1)]


def sum_quintic_faulhaber(n: int) -> int:
    """Compute sum_{k=1}^n k^5 in O(1) time via Faulhaber's formula."""
    if n <= 0:
        return 0
    return (n * n * (n + 1) * (n + 1) * (2 * n * n + 2 * n - 1)) // 12


if __name__ == "__main__":
    assert is_quintic(32) is True
    assert is_quintic(243) is True
    assert is_quintic(100) is False
    assert is_quintic(0) is True
    assert is_quintic(-32) is True
    assert quintic_range(5) == [1, 32, 243, 1024, 3125]
    assert quintic_root(32) == 2
    assert quintic_root(-243) == -3
    assert quintic_root(100) is None
    # Large precision check beyond 2^53 float mantissa
    big = 100003 ** 5
    assert quintic_root(big) == 100003
    assert sum_quintic_faulhaber(5) == sum(quintic_range(5)) == 4425

    print("[PASS] Problem 127: quintic number passed all tests.")
