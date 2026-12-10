"""
Problem 90: Check and Generate Lucas Numbers
Difficulty: Beginner / Easy

Problem Statement:
Lucas numbers follow the same recurrence relation as Fibonacci numbers
(L(n) = L(n-1) + L(n-2)), with L(0) = 2, L(1) = 1.
First few Lucas numbers: 2, 1, 3, 4, 7, 11, 18, 29, 47, ...

Concepts:
- Iterative sequence generation
- Matrix exponentiation in O(log n) time
- Algebraic Fibonacci-Lucas identity L(n)^2 - 5*F(n)^2 = 4*(-1)^n
"""


def get_lucas_number(n: int) -> int:
    """Return the n-th Lucas number."""
    if n < 0:
        raise ValueError("n must be non-negative")
    if n == 0:
        return 2
    if n == 1:
        return 1
    a, b = 2, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


def is_lucas_number(val: int) -> bool:
    """Check if val is present in the Lucas sequence."""
    if val < 1:
        return False
    if val in (1, 2):
        return True
    a, b = 2, 1
    while b < val:
        a, b = b, a + b
    return b == val


def get_lucas_matrix(n: int) -> int:
    """Compute nth Lucas number in O(log n) time using matrix exponentiation."""
    if n == 0:
        return 2
    if n == 1:
        return 1

    def _mult(A, B):
        return [
            [A[0][0]*B[0][0] + A[0][1]*B[1][0], A[0][0]*B[0][1] + A[0][1]*B[1][1]],
            [A[1][0]*B[0][0] + A[1][1]*B[1][0], A[1][0]*B[0][1] + A[1][1]*B[1][1]]
        ]

    def _pow(M, p):
        res = [[1, 0], [0, 1]]
        base = M
        while p > 0:
            if p % 2 == 1:
                res = _mult(res, base)
            base = _mult(base, base)
            p //= 2
        return res

    T = _pow([[1, 1], [1, 0]], n - 1)
    return T[0][0] * 1 + T[0][1] * 2


def lucas_sequence(count: int) -> list[int]:
    """Generate the first count Lucas numbers starting at L(0) = 2."""
    if count <= 0:
        return []
    if count == 1:
        return [2]
    seq = [2, 1]
    for _ in range(2, count):
        seq.append(seq[-1] + seq[-2])
    return seq


def verify_lucas_fibonacci_identity(n: int) -> bool:
    """Verify the Diophantine identity L(n)^2 - 5 * F(n)^2 == 4 * (-1)^n."""
    def fib(k: int) -> int:
        a, b = 0, 1
        for _ in range(k):
            a, b = b, a + b
        return a

    l_n = get_lucas_matrix(n)
    f_n = fib(n)
    return (l_n * l_n - 5 * f_n * f_n) == 4 * ((-1) ** n)


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 90: Lucas Number Tests")
    print("=" * 50)

    test_cases = [
        (0, 2),
        (1, 1),
        (2, 3),
        (3, 4),
        (4, 7),
        (5, 11),
        (6, 18),
    ]

    for n, expected in test_cases:
        assert get_lucas_number(n) == expected
        assert get_lucas_matrix(n) == expected
        assert is_lucas_number(expected) is True
        assert verify_lucas_fibonacci_identity(n) is True

    assert is_lucas_number(5) is False
    assert is_lucas_number(6) is False
    assert is_lucas_number(29) is True
    assert lucas_sequence(7) == [2, 1, 3, 4, 7, 11, 18]

    print("[PASS] All Lucas Number tests passed successfully!")
