"""
Problem 45: Check if a List is Sorted
Difficulty: Beginner / Easy

Problem Statement:
Given a list of numbers, check if it is sorted in non-decreasing (ascending) order.
An empty list or single-element list is considered sorted.
Example: [1, 2, 2, 4, 5] -> True
Example: [1, 3, 2, 4] -> False

Concepts:
- Pairwise comparison in a loop (nums[i] <= nums[i+1])
- Early exit optimization
- Contiguous sorted run analysis
"""

from typing import List


def is_sorted_loop(nums: List[int]) -> bool:
    """Check if list is sorted using adjacent loop comparison (O(N) time, O(1) space)."""
    for i in range(len(nums) - 1):
        if nums[i] > nums[i + 1]:
            return False
    return True


def is_sorted_pythonic(nums: List[int]) -> bool:
    """Check using all() and zip()."""
    return all(x <= y for x, y in zip(nums, nums[1:]))


def is_strictly_monotonic(nums: list) -> bool:
    """Return True if list is strictly increasing or strictly decreasing without duplicate adjacent values."""
    if len(nums) <= 1:
        return True
    inc = all(nums[i] < nums[i + 1] for i in range(len(nums) - 1))
    dec = all(nums[i] > nums[i + 1] for i in range(len(nums) - 1))
    return inc or dec


def is_sorted_order(nums: List[int], reverse: bool = False) -> bool:
    """Check if list is sorted in ascending (reverse=False) or descending (reverse=True) order."""
    if reverse:
        return all(x >= y for x, y in zip(nums, nums[1:]))
    return is_sorted_pythonic(nums)


def longest_sorted_subarray_length(nums: List[int]) -> int:
    """Return the length of the longest contiguous non-decreasing subarray."""
    if not nums:
        return 0
    best = 1
    current = 1
    for i in range(1, len(nums)):
        if nums[i] >= nums[i - 1]:
            current += 1
            best = max(best, current)
        else:
            current = 1
    return best


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 45: Check Sorted List Tests")
    print("=" * 50)

    test_cases = [
        ([1, 2, 3, 4, 5], True),
        ([1, 2, 2, 3, 5], True),
        ([5, 4, 3, 2, 1], False),
        ([1, 3, 2, 4], False),
        ([], True),
        ([42], True),
        ([-10, -5, 0, 5, 10], True),
    ]

    for nums, expected in test_cases:
        r1 = is_sorted_loop(nums)
        r2 = is_sorted_pythonic(nums)
        assert r1 == expected and r2 == expected
    assert is_strictly_monotonic([1, 2, 3, 4]) is True
    assert is_strictly_monotonic([4, 3, 2, 1]) is True
    assert is_strictly_monotonic([1, 2, 2, 3]) is False

    assert is_sorted_order([5, 4, 4, 1], reverse=True) is True
    assert longest_sorted_subarray_length([1, 3, 5, 4, 7]) == 3
    assert longest_sorted_subarray_length([2, 2, 2, 2]) == 4
    assert longest_sorted_subarray_length([]) == 0

    print("[PASS] All Check Sorted List tests passed successfully!")
