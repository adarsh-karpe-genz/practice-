"""
Problem 49: Matrix Transpose
Difficulty: Beginner / Easy

Problem Statement:
Given a 2D matrix (list of lists), calculate and return its transpose.
The transpose of a matrix turns its rows into columns and columns into rows.
Example:
  [[1, 2, 3],
   [4, 5, 6]]
Transposed:
  [[1, 4],
   [2, 5],
   [3, 6]]

Concepts:
- Nested list comprehension & zip(*matrix)
- In-place square matrix transposition
- 90-degree clockwise rotation via transpose + row reverse
"""

from typing import List


def transpose_matrix_comprehension(matrix: List[List[int]]) -> List[List[int]]:
    """Method 1: Nested list comprehension."""
    if not matrix or not matrix[0]:
        return []
    rows, cols = len(matrix), len(matrix[0])
    return [[matrix[r][c] for r in range(rows)] for c in range(cols)]


def transpose_matrix_zip(matrix: List[List[int]]) -> List[List[int]]:
    """Method 2: Using zip(*matrix) unpacking trick."""
    if not matrix or not matrix[0]:
        return []
    return [list(row) for row in zip(*matrix)]


def transpose_square_in_place(matrix: list[list]) -> list[list]:
    """Transpose an n x n square matrix in place without auxiliary storage."""
    n = len(matrix)
    for i in range(n):
        for j in range(i + 1, n):
            matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
    return matrix


def is_symmetric_matrix(matrix: List[List[int]]) -> bool:
    """Check if square matrix equals its own transpose (M == M^T)."""
    if not matrix or len(matrix) != len(matrix[0]):
        return False
    return matrix == transpose_matrix_zip(matrix)


def rotate_matrix_90_clockwise(matrix: List[List[int]]) -> List[List[int]]:
    """Rotate an n x n matrix 90 degrees clockwise using transpose and row reversal."""
    transposed = transpose_matrix_zip(matrix)
    return [list(reversed(row)) for row in transposed]


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 49: Matrix Transpose Tests")
    print("=" * 50)

    test_matrix = [
        [1, 2, 3],
        [4, 5, 6]
    ]
    expected = [
        [1, 4],
        [2, 5],
        [3, 6]
    ]

    r1 = transpose_matrix_comprehension(test_matrix)
    r2 = transpose_matrix_zip(test_matrix)
    assert r1 == expected
    assert r2 == expected

    sq = [[1, 2], [3, 4]]
    assert transpose_matrix_zip(sq) == [[1, 3], [2, 4]]
    m = [[1, 2], [3, 4]]
    transpose_square_in_place(m)
    assert m == [[1, 3], [2, 4]]

    assert is_symmetric_matrix([[1, 2], [2, 1]]) is True
    assert is_symmetric_matrix([[1, 2], [3, 4]]) is False
    assert rotate_matrix_90_clockwise([[1, 2], [3, 4]]) == [[3, 1], [4, 2]]

    print("[PASS] All Matrix Transpose tests passed successfully!")
