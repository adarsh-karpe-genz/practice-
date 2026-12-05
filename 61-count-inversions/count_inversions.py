"""
Problem 61: Count Inversions in an Array
Difficulty: Beginner / Easy

Problem Statement:
An inversion in an array A occurs when i < j and A[i] > A[j].
Given a list of integers, count the total number of inversions.
Example: [2, 4, 1, 3, 5] -> Inversions: (2, 1), (4, 1), (4, 3) -> Total 3

Concepts:
- Nested loop comparison O(N^2)
- Merge sort inversion counting O(N log N)
- Enumerating inverted pairs and near-sorted threshold checks
"""

from typing import List, Tuple


def count_inversions_simple(nums: List[int]) -> int:
    """Count inversions using standard nested loops O(N^2)."""
    count = 0
    n = len(nums)
    for i in range(n):
        for j in range(i + 1, n):
            if nums[i] > nums[j]:
                count += 1
    return count


def count_inversions_merge_sort(nums: list[int]) -> int:
    """Count inversions in O(n log n) time using enhanced merge sort."""
    def _sort(arr):
        if len(arr) <= 1:
            return arr, 0
        mid = len(arr) // 2
        left, inv_l = _sort(arr[:mid])
        right, inv_r = _sort(arr[mid:])
        merged = []
        i, j = 0, 0
        inv_split = 0
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                merged.append(left[i])
                i += 1
            else:
                merged.append(right[j])
                inv_split += len(left) - i
                j += 1
        merged.extend(left[i:])
        merged.extend(right[j:])
        return merged, inv_l + inv_r + inv_split
    _, total_inv = _sort(nums)
    return total_inv


def list_inversion_pairs(nums: List[int]) -> List[Tuple[int, int]]:
    """Return all inverted pairs (nums[i], nums[j]) with i < j and nums[i] > nums[j]."""
    pairs = []
    n = len(nums)
    for i in range(n):
        for j in range(i + 1, n):
            if nums[i] > nums[j]:
                pairs.append((nums[i], nums[j]))
    return pairs


def is_almost_sorted(nums: List[int], max_inversions: int = 1) -> bool:
    """Return True if array requires at most max_inversions swaps to sort."""
    return count_inversions_merge_sort(nums) <= max_inversions


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 61: Count Inversions Tests")
    print("=" * 50)

    test_cases = [
        ([2, 4, 1, 3, 5], 3),
        ([1, 2, 3, 4, 5], 0),
        ([5, 4, 3, 2, 1], 10),
        ([1], 0),
        ([], 0),
    ]

    for nums, expected in test_cases:
        res = count_inversions_simple(nums)
        assert res == expected, f"Failed for {nums}"
        assert count_inversions_merge_sort(nums) == expected

    assert list_inversion_pairs([2, 4, 1, 3, 5]) == [(2, 1), (4, 1), (4, 3)]
    assert is_almost_sorted([1, 3, 2, 4], max_inversions=1) is True
    assert is_almost_sorted([4, 3, 2, 1], max_inversions=1) is False

    print("[PASS] All Count Inversions tests passed successfully!")
