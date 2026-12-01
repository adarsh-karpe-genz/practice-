"""
Problem 33: Find All Pairs with a Given Sum
Difficulty: Beginner / Easy

Problem Statement:
Given a list of integers and a target sum, find all unique pairs of numbers
that add up to the target sum. Each pair should appear only once.
Example: nums = [1, 5, 3, 7, 9, 2, 6, 3], target = 8
         -> [(1, 7), (5, 3), (2, 6)]  (pairs summing to 8)

Concepts:
- Hash Set for O(N) lookup
- Tracking seen complements to avoid duplicate pairs
- Sorting pairs for consistent output format
"""

from typing import List, Tuple


def find_pairs_with_sum(nums: List[int], target: int) -> List[Tuple[int, int]]:
    """Find all unique pairs summing to target using a hash set (O(N) time)."""
    seen = set()
    used = set()
    pairs = []

    for num in nums:
        complement = target - num
        if complement in seen and (min(num, complement), max(num, complement)) not in used:
            pair = (min(num, complement), max(num, complement))
            pairs.append(pair)
            used.add(pair)
        seen.add(num)

    return sorted(pairs)


def find_pairs_two_pointer(sorted_nums: list[int], target: int) -> list[tuple[int, int]]:
    """O(n) two-pointer search for pairs with sum in an already sorted array."""
    pairs = set()
    left, right = 0, len(sorted_nums) - 1
    while left < right:
        curr = sorted_nums[left] + sorted_nums[right]
        if curr == target:
            pairs.add((sorted_nums[left], sorted_nums[right]))
            left += 1
            right -= 1
        elif curr < target:
            left += 1
        else:
            right -= 1
    return sorted(list(pairs))


def count_pairs_with_sum(nums: List[int], target: int) -> int:
    """
    Count total index pairs (i, j) with i < j such that nums[i] + nums[j] == target.
    Handles duplicate values in O(N) time using a frequency map.
    """
    freq: dict[int, int] = {}
    count = 0
    for num in nums:
        complement = target - num
        count += freq.get(complement, 0)
        freq[num] = freq.get(num, 0) + 1
    return count


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 33: Pairs with Sum Tests")
    print("=" * 50)

    test_cases = [
        ([1, 5, 3, 7, 9, 2, 6, 3], 8, [(1, 7), (2, 6), (3, 5)]),
        ([1, 2, 3, 4, 5], 6, [(1, 5), (2, 4)]),
        ([0, 0, 0], 0, [(0, 0)]),
        ([10, 20, 30], 100, []),
        ([-1, 1, 0, 2, -2], 0, [(-2, 2), (-1, 1)]),
    ]

    for nums, target, expected in test_cases:
        res = find_pairs_with_sum(nums, target)
        assert res == expected, f"Failed for {nums}, target={target}"
    assert find_pairs_two_pointer([1, 2, 3, 4, 5], 6) == [(1, 5), (2, 4)]

    # Count pairs with duplicates: [1, 5, 7, -1, 5] target=6 -> (1,5), (1,5), (7,-1) => 3
    assert count_pairs_with_sum([1, 5, 7, -1, 5], 6) == 3
    assert count_pairs_with_sum([1, 1, 1, 1], 2) == 6

    print("[PASS] All Pairs with Sum tests passed successfully!")
