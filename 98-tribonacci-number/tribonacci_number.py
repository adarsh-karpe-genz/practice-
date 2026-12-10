"""
Problem 98: Check Tribonacci Number
Difficulty: Beginner / Easy

Problem Statement:
The Tribonacci sequence is a generalization of Fibonacci where each term
is the sum of the preceding three terms:
  T(0) = 0, T(1) = 1, T(2) = 1
  T(n) = T(n - 1) + T(n - 2) + T(n - 3) for n >= 3

Concepts:
- Sum of three previous terms
- O(log n) 3x3 matrix exponentiation for Tribonacci
- Membership checking
"""


def get_tribonacci_number(n: int) -> int:
    """Return the n-th Tribonacci number."""
    if n == 0:
        return 0
    if n in (1, 2):
        return 1

    a, b, c = 0, 1, 1
    for _ in range(3, n + 1):
        a, b, c = b, c, a + b + c
    return c


def get_tribonacci_matrix(n: int) -> int:
    """Compute T(n) in O(log n) time using 3x3 matrix exponentiation."""
    if n == 0:
        return 0
    if n in (1, 2):
        return 1

    def mat_mult(A, B):
        return [
            [sum(A[i][k] * B[k][j] for k in range(3)) for j in range(3)]
            for i in range(3)
        ]

    def mat_pow(M, exp):
        res = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
        base = M
        while exp > 0:
            if exp & 1:
                res = mat_mult(res, base)
            base = mat_mult(base, base)
            exp >>= 1
        return res

    T = [
        [1, 1, 1],
        [1, 0, 0],
        [0, 1, 0],
    ]
    M = mat_pow(T, n - 2)
    return M[0][0] * 1 + M[0][1] * 1 + M[0][2] * 0


def is_tribonacci_number(val: int) -> bool:
    """Check if val belongs to the Tribonacci sequence."""
    if val < 0:
        return False
    if val in (0, 1):
        return True
    a, b, c = 0, 1, 1
    while c < val:
        a, b, c = b, c, a + b + c
    return c == val


def tribonacci_sequence(count: int) -> list[int]:
    """Generate first count Tribonacci numbers starting from n=0."""
    return [get_tribonacci_number(i) for i in range(count)]


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 98: Tribonacci Number Tests")
    print("=" * 50)

    test_cases = [
        (0, 0),
        (1, 1),
        (2, 1),
        (3, 2),
        (4, 4),
        (5, 7),
        (6, 13),
        (7, 24),
        (8, 44),
    ]

    for n, expected in test_cases:
        assert get_tribonacci_number(n) == expected
        assert get_tribonacci_matrix(n) == expected
        assert is_tribonacci_number(expected) is True

    assert is_tribonacci_number(3) is False
    assert is_tribonacci_number(5) is False
    assert is_tribonacci_number(6) is False
    assert tribonacci_sequence(8) == [0, 1, 1, 2, 4, 7, 13, 24]

    print("[PASS] All Tribonacci Number tests passed successfully!")
