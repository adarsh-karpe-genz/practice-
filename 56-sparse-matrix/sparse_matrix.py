"""
Problem 56: Check if Matrix is Sparse
Difficulty: Beginner / Easy

Problem Statement:
A sparse matrix is a matrix in which the number of zero elements is strictly
greater than the number of non-zero elements.
Given a 2D matrix (list of lists), determine if it is a sparse matrix.
Example:
  [[1, 0, 0],
   [0, 0, 2],
   [0, 3, 0]]
Zeros: 7, Non-zeros: 2 -> 7 > (9 / 2) -> True

Concepts:
- 2D matrix traversal (nested loops / sum generator)
- Dictionary of Keys (DOK) compression and reconstruction
- Matrix sparsity / density ratio calculation
"""

from typing import List


def is_sparse_matrix(matrix: List[List[int]]) -> bool:
    """Check if zeros strictly exceed half the total elements in matrix."""
    if not matrix or not matrix[0]:
        return False

    rows = len(matrix)
    cols = len(matrix[0])
    total_elements = rows * cols

    zero_count = sum(row.count(0) for row in matrix)
    return zero_count > (total_elements / 2)


def to_dok_sparse(matrix: list[list[int]]) -> dict[tuple[int, int], int]:
    """Compress matrix into Dictionary of Keys (DOK) format storing only non-zero entries."""
    dok = {}
    for r, row in enumerate(matrix):
        for c, val in enumerate(row):
            if val != 0:
                dok[(r, c)] = val
    return dok


def from_dok_sparse(dok: dict[tuple[int, int], int], rows: int, cols: int) -> List[List[int]]:
    """Reconstruct dense 2D matrix from DOK sparse representation."""
    matrix = [[0] * cols for _ in range(rows)]
    for (r, c), val in dok.items():
        if 0 <= r < rows and 0 <= c < cols:
            matrix[r][c] = val
    return matrix


def sparse_matrix_sparsity(matrix: List[List[int]]) -> float:
    """Return fraction of matrix elements equal to zero."""
    if not matrix or not matrix[0]:
        return 0.0
    total = len(matrix) * len(matrix[0])
    zeros = sum(row.count(0) for row in matrix)
    return round(zeros / total, 4)


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 56: Sparse Matrix Tests")
    print("=" * 50)

    sparse_sample = [
        [1, 0, 0],
        [0, 0, 2],
        [0, 3, 0]
    ]

    dense_sample = [
        [1, 2, 3],
        [4, 0, 6],
        [7, 8, 9]
    ]

    assert is_sparse_matrix(sparse_sample) is True
    assert is_sparse_matrix(dense_sample) is False
    assert is_sparse_matrix([[0]]) is True
    assert is_sparse_matrix([[1]]) is False

    dok = to_dok_sparse([[0, 0, 3], [4, 0, 0]])
    assert dok == {(0, 2): 3, (1, 0): 4}
    assert from_dok_sparse(dok, 2, 3) == [[0, 0, 3], [4, 0, 0]]
    assert sparse_matrix_sparsity([[0, 0, 3], [4, 0, 0]]) == round(4 / 6, 4)

    print("[PASS] All Sparse Matrix tests passed successfully!")
