"""
Problem 93: Check Cullen Number
Difficulty: Beginner / Easy

Problem Statement:
A Cullen number is any natural number of the form:
  C_n = n * 2^n + 1, where n >= 1.
First few Cullen numbers: 3, 9, 25, 65, 161, ...

Concepts:
- Sequence generation formula n * (1 << n) + 1
- Relationship with Woodall numbers: C_n - W_n = 2 and C_n + W_n = n * 2^(n+1)
"""


def is_cullen_number(val: int) -> bool:
    """Check if val is of the form n * 2^n + 1 for n >= 1."""
    return get_cullen_index(val) is not None


def cullen_sequence(count: int) -> list[int]:
    """Generate first count Cullen numbers n * 2^n + 1 starting from n=1."""
    return [n * (1 << n) + 1 for n in range(1, count + 1)]


def get_cullen_index(c_val: int) -> int | None:
    """Return n such that c_val = n * 2^n + 1, or None if not a Cullen number."""
    if c_val < 3:
        return None
    n = 1
    while True:
        val = n * (1 << n) + 1
        if val == c_val:
            return n
        if val > c_val:
            return None
        n += 1


def verify_cullen_woodall_identities(n: int) -> bool:
    """
    Verify C_n + W_n == n * 2^(n+1) and C_n - W_n == 2 for n >= 1,
    where C_n = n*2^n + 1 and W_n = n*2^n - 1.
    """
    if n < 1:
        raise ValueError("n must be >= 1")
    c_n = n * (1 << n) + 1
    w_n = n * (1 << n) - 1
    return (c_n - w_n == 2) and (c_n + w_n == n * (1 << (n + 1)))


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 93: Cullen Number Tests")
    print("=" * 50)

    test_cases = [
        (3, True),
        (9, True),
        (25, True),
        (65, True),
        (161, True),
        (4, False),
        (10, False),
        (30, False),
    ]

    for num, expected in test_cases:
        assert is_cullen_number(num) == expected, f"Failed for {num}"
    assert cullen_sequence(4) == [3, 9, 25, 65]
    assert get_cullen_index(25) == 3
    assert get_cullen_index(30) is None
    for k in range(1, 10):
        assert verify_cullen_woodall_identities(k) is True

    print("[PASS] All Cullen Number tests passed successfully!")
