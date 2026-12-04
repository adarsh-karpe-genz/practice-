"""
Problem 55: Cumulative Sum (Prefix Sum / Running Total)
Difficulty: Beginner / Easy

Problem Statement:
Given a list of numbers, return a new list where each element at index i
is the sum of all elements from index 0 to i (running sum / prefix sum).
Example: [1, 2, 3, 4] -> [1, 3, 6, 10]
Example: [1, 1, 1, 1, 1] -> [1, 2, 3, 4, 5]

Concepts:
- Accumulator variable pattern
- itertools.accumulate standard library comparison
- Equilibrium pivot index search via prefix sums
"""

import itertools
from typing import List


def cumulative_sum_loop(nums: List[int | float]) -> List[int | float]:
    """Method 1: Iterative accumulator loop (O(N) time, O(N) space)."""
    running_total = 0
    result = []
    for num in nums:
        running_total += num
        result.append(running_total)
    return result


def cumulative_sum_itertools(nums: List[int | float]) -> List[int | float]:
    """Method 2: Using itertools.accumulate."""
    return list(itertools.accumulate(nums))


def range_sum(prefix: list[int], left: int, right: int) -> int:
    """Return sum of elements from index left to right inclusive in O(1)."""
    return prefix[right] - (prefix[left - 1] if left > 0 else 0)


def pivot_index(nums: List[int]) -> int:
    """
    Find leftmost index i where sum(nums[:i]) == sum(nums[i+1:]) in O(N) time and O(1) space.
    Returns -1 if no equilibrium pivot exists.
    """
    total = sum(nums)
    left_sum = 0
    for i, val in enumerate(nums):
        if left_sum == total - left_sum - val:
            return i
        left_sum += val
    return -1


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 55: Cumulative Sum Tests")
    print("=" * 50)

    test_cases = [
        ([1, 2, 3, 4], [1, 3, 6, 10]),
        ([1, 1, 1, 1, 1], [1, 2, 3, 4, 5]),
        ([3, 1, 2, 10, 1], [3, 4, 6, 16, 17]),
        ([], []),
        ([5], [5]),
        ([-1, -2, -3], [-1, -3, -6]),
    ]

    for nums, expected in test_cases:
        r1 = cumulative_sum_loop(nums)
        r2 = cumulative_sum_itertools(nums)
        assert r1 == expected
        assert r2 == expected
    pref = cumulative_sum_loop([1, 2, 3, 4, 5])
    assert range_sum(pref, 1, 3) == 9

    assert pivot_index([1, 7, 3, 6, 5, 6]) == 3
    assert pivot_index([1, 2, 3]) == -1
    assert pivot_index([2, 1, -1]) == 0

    print("[PASS] All Cumulative Sum tests passed successfully!")
