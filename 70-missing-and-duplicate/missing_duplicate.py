"""
Problem 70: Find Missing and Duplicate Number (Set Mismatch)
Difficulty: Beginner / Easy

Problem Statement:
Given an array containing N numbers from 1 to N, one number was accidentally
duplicated and one number went missing. Find and return both as (duplicate, missing).
Example: [1, 2, 2, 4] -> Duplicate is 2, Missing is 3 -> (2, 3)

Concepts:
- Frequency counting using collections.Counter
- In-place sign negation in O(1) extra space
- Algebraic sum and sum-of-squares equations in O(1) extra space (non-mutating)
"""

from collections import Counter
from typing import List, Tuple


def find_error_nums(nums: List[int]) -> Tuple[int, int]:
    """Find the duplicated and missing numbers from 1 to N."""
    n = len(nums)
    counts = Counter(nums)
    duplicate = -1
    missing = -1

    for i in range(1, n + 1):
        c = counts.get(i, 0)
        if c == 2:
            duplicate = i
        elif c == 0:
            missing = i

    return duplicate, missing


def find_error_nums_in_place(nums: list[int]) -> tuple[int, int]:
    """Find duplicate and missing numbers using in-place sign negation in O(1) extra space."""
    arr = nums.copy()
    dup = -1
    for x in arr:
        val = abs(x)
        if arr[val - 1] < 0:
            dup = val
        else:
            arr[val - 1] = -arr[val - 1]
    missing = -1
    for i in range(len(arr)):
        if arr[i] > 0:
            missing = i + 1
            break
    return (dup, missing)


def find_error_nums_math(nums: List[int]) -> Tuple[int, int]:
    """
    Non-mutating O(N) time, O(1) space algebraic solution using sum and sum of squares:
    Let x = duplicate, y = missing.
    diff = x - y = sum(nums) - n*(n+1)//2
    sq_diff = x^2 - y^2 = sum(num^2) - n*(n+1)*(2n+1)//6
    sum_xy = x + y = sq_diff // diff
    """
    n = len(nums)
    expected_sum = n * (n + 1) // 2
    expected_sq = n * (n + 1) * (2 * n + 1) // 6

    diff = sum(nums) - expected_sum
    sq_diff = sum(x * x for x in nums) - expected_sq
    sum_xy = sq_diff // diff

    dup = (diff + sum_xy) // 2
    miss = sum_xy - dup
    return (dup, miss)


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 70: Missing and Duplicate Tests")
    print("=" * 50)

    test_cases = [
        ([1, 2, 2, 4], (2, 3)),
        ([1, 1], (1, 2)),
        ([2, 2], (2, 1)),
        ([3, 2, 3, 4, 5], (3, 1)),
    ]

    for nums, expected in test_cases:
        assert find_error_nums(nums) == expected
        assert find_error_nums_in_place(nums) == expected
        assert find_error_nums_math(nums) == expected

    print("[PASS] All Missing and Duplicate tests passed successfully!")
