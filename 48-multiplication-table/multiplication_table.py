"""
Problem 48: Generate Multiplication Table
Difficulty: Beginner / Easy

Problem Statement:
Given an integer n, generate the multiplication table for n from 1 to 10.
Return the results as a list of formatted strings, e.g. "n x i = result".
Also provide a function returning the raw multiples as a list of integers.
Example: n = 5 -> [5, 10, 15, 20, 25, 30, 35, 40, 45, 50]

Concepts:
- For loops with range(1, 11)
- String formatting with f-strings
- Arithmetic series closed-form validation
"""

from typing import List, Generator


def get_multiplication_table(n: int, up_to: int = 10) -> List[int]:
    """Return list of multiples of n up to given count."""
    return [n * i for i in range(1, up_to + 1)]


def format_multiplication_table(n: int, up_to: int = 10) -> List[str]:
    """Return formatted lines: 'n x i = result'."""
    return [f"{n} x {i} = {n * i}" for i in range(1, up_to + 1)]


def multiplication_matrix(size: int) -> list[list[int]]:
    """Generate size x size multiplication table as a 2D matrix."""
    return [[i * j for j in range(1, size + 1)] for i in range(1, size + 1)]


def multiplication_table_generator(n: int, up_to: int = 10) -> Generator[int, None, None]:
    """Yield multiples of n lazily from 1 to up_to."""
    for i in range(1, up_to + 1):
        yield n * i


def sum_of_multiplication_table(n: int, up_to: int = 10) -> int:
    """Compute sum of n * 1 + n * 2 + ... + n * up_to in O(1) time."""
    if up_to <= 0:
        return 0
    return n * (up_to * (up_to + 1) // 2)


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 48: Multiplication Table Tests")
    print("=" * 50)

    expected_raw = [5, 10, 15, 20, 25, 30, 35, 40, 45, 50]
    raw = get_multiplication_table(5)
    assert raw == expected_raw
    assert list(multiplication_table_generator(5)) == expected_raw
    assert sum_of_multiplication_table(5, 10) == sum(expected_raw) == 275

    formatted = format_multiplication_table(5, 3)
    assert formatted == ["5 x 1 = 5", "5 x 2 = 10", "5 x 3 = 15"]
    assert multiplication_matrix(3) == [[1, 2, 3], [2, 4, 6], [3, 6, 9]]

    print("[PASS] All Multiplication Table tests passed successfully!")
