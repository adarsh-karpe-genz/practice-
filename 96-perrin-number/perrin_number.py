"""
Problem 96: Check Perrin Number
Difficulty: Beginner / Easy

Problem Statement:
The Perrin sequence is defined by recurrence:
  P(0) = 3, P(1) = 0, P(2) = 2
  P(n) = P(n - 2) + P(n - 3) for n >= 3

Concepts:
- Third-order linear recurrence
- O(log n) 3x3 modular matrix exponentiation for fast Perrin pseudoprime checks
"""


def get_perrin_number(n: int) -> int:
    """Return the n-th Perrin number."""
    if n == 0:
        return 3
    if n == 1:
        return 0
    if n == 2:
        return 2

    p0, p1, p2 = 3, 0, 2
    for _ in range(3, n + 1):
        p_next = p1 + p0
        p0, p1, p2 = p1, p2, p_next
    return p2


def get_perrin_mod(n: int, mod: int) -> int:
    """Compute P(n) % mod in O(log n) time using 3x3 matrix exponentiation."""
    if n == 0:
        return 3 % mod
    if n == 1:
        return 0
    if n == 2:
        return 2 % mod

    def mat_mult(A, B):
        C = [[0, 0, 0] for _ in range(3)]
        for i in range(3):
            for k in range(3):
                if A[i][k]:
                    for j in range(3):
                        C[i][j] = (C[i][j] + A[i][k] * B[k][j]) % mod
        return C

    def mat_pow(M, exp):
        res = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
        base = M
        while exp > 0:
            if exp & 1:
                res = mat_mult(res, base)
            base = mat_mult(base, base)
            exp >>= 1
        return res

    # [P(k), P(k-1), P(k-2)]^T = T * [P(k-1), P(k-2), P(k-3)]^T
    T = [
        [0, 1, 1],
        [1, 0, 0],
        [0, 1, 0],
    ]
    M = mat_pow(T, n - 2)
    return (M[0][0] * 2 + M[0][1] * 0 + M[0][2] * 3) % mod


def is_perrin_number(val: int) -> bool:
    """Check if val belongs to the Perrin sequence."""
    if val < 0:
        return False
    if val in (3, 0, 2):
        return True
    p0, p1, p2 = 3, 0, 2
    while p2 < val:
        p_next = p1 + p0
        p0, p1, p2 = p1, p2, p_next
        if p2 == val:
            return True
    return False


def is_perrin_pseudoprime(n: int) -> bool:
    """A composite integer n is a Perrin pseudoprime if n divides P(n)."""
    if n < 4:
        return False
    is_comp = any(n % d == 0 for d in range(2, int(n**0.5) + 1))
    if not is_comp:
        return False
    return get_perrin_mod(n, n) == 0


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 96: Perrin Number Tests")
    print("=" * 50)

    test_cases = [
        (0, 3),
        (1, 0),
        (2, 2),
        (3, 3),
        (4, 2),
        (5, 5),
        (6, 5),
        (7, 7),
        (8, 10),
        (9, 12),
        (10, 17),
    ]

    for n, expected in test_cases:
        assert get_perrin_number(n) == expected
        assert get_perrin_mod(n, 10**9) == expected
        assert is_perrin_number(expected) is True

    assert is_perrin_number(4) is False
    assert is_perrin_number(6) is False
    # 271441 = 521^2 is the smallest unrestricted Perrin pseudoprime
    assert is_perrin_pseudoprime(271441) is True
    assert is_perrin_pseudoprime(15) is False

    print("[PASS] All Perrin Number tests passed successfully!")
