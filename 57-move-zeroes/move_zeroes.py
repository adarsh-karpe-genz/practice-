"""
Problem 57: Move Zeroes to End of List
Difficulty: Beginner / Easy

Problem Statement:
Given a list of integers, move all 0s to the end of it while maintaining
the relative order of the non-zero elements.
Do this in-place or return a new list.
Example: [0, 1, 0, 3, 12] -> [1, 3, 12, 0, 0]

Concepts:
- Two-pointer technique (in-place modification)
- O(N) time complexity, O(1) auxiliary space
- Order-preserving predicate partitioning
"""

from typing import List, Callable


def move_zeroes_in_place(nums: List[int]) -> List[int]:
    """Method 1: Two-pointer in-place shift (O(N) time, O(1) space)."""
    arr = nums[:]
    insert_pos = 0

    for num in arr:
        if num != 0:
            arr[insert_pos] = num
            insert_pos += 1

    while insert_pos < len(arr):
        arr[insert_pos] = 0
        insert_pos += 1

    return arr


def move_zeroes_pythonic(nums: List[int]) -> List[int]:
    """Method 2: List comprehension filtering."""
    non_zeroes = [x for x in nums if x != 0]
    zeroes = [0] * (len(nums) - len(non_zeroes))
    return non_zeroes + zeroes


def move_zeroes_to_front(nums: list[int]) -> list[int]:
    """Move all zeroes to the front while maintaining relative order of non-zeroes."""
    zeroes = [x for x in nums if x == 0]
    non_zeroes = [x for x in nums if x != 0]
    return zeroes + non_zeroes


def stable_partition(nums: List[int], predicate: Callable[[int], bool]) -> List[int]:
    """Partition elements matching predicate to the front while preserving relative order."""
    matching = [x for x in nums if predicate(x)]
    rest = [x for x in nums if not predicate(x)]
    return matching + rest


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 57: Move Zeroes Tests")
    print("=" * 50)

    test_cases = [
        ([0, 1, 0, 3, 12], [1, 3, 12, 0, 0]),
        ([0, 0, 1], [1, 0, 0]),
        ([1, 2, 3], [1, 2, 3]),
        ([0, 0, 0], [0, 0, 0]),
        ([], []),
        ([42], [42]),
    ]

    for nums, expected in test_cases:
        r1 = move_zeroes_in_place(nums)
        r2 = move_zeroes_pythonic(nums)
        assert r1 == expected
        assert r2 == expected
    assert move_zeroes_to_front([0, 1, 0, 3, 12]) == [0, 0, 1, 3, 12]
    assert stable_partition([1, 2, 3, 4, 5, 6], lambda x: x % 2 == 0) == [2, 4, 6, 1, 3, 5]

    print("[PASS] All Move Zeroes tests passed successfully!")
