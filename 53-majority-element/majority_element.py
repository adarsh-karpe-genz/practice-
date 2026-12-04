"""
Problem 53: Find Majority Element (Boyer-Moore Voting Algorithm)
Difficulty: Beginner / Easy

Problem Statement:
Given a list of numbers of size N, find the majority element that appears
more than N // 2 times. Assume a majority element always exists.
Example: [3, 2, 3] -> 3
Example: [2, 2, 1, 1, 1, 2, 2] -> 2

Concepts:
- Boyer-Moore Voting Algorithm: O(N) time, O(1) space
- Dictionary frequency counter: O(N) time, O(N) space
- Generalized Misra-Gries / Boyer-Moore n/k algorithm
"""

from typing import List
from collections import Counter


def majority_element_boyer_moore(nums: List[int]) -> int:
    """Find majority element using Boyer-Moore Voting Algorithm (O(1) space)."""
    candidate = None
    count = 0

    for num in nums:
        if count == 0:
            candidate = num
            count = 1
        elif num == candidate:
            count += 1
        else:
            count -= 1

    return candidate


def majority_element_dict(nums: List[int]) -> int:
    """Find majority element using dictionary counter."""
    counts = {}
    threshold = len(nums) // 2
    for num in nums:
        counts[num] = counts.get(num, 0) + 1
        if counts[num] > threshold:
            return num
    return nums[0]


def elements_appearing_more_than_n_over_k(nums: list, k: int) -> list:
    """Return all elements appearing strictly more than len(nums) // k times."""
    threshold = len(nums) // k
    counts = Counter(nums)
    return sorted([x for x, c in counts.items() if c > threshold])


def boyer_moore_generalized_n_over_k(nums: List[int], k: int = 3) -> List[int]:
    """
    Find all elements appearing > N // k times using O(k) space Misra-Gries voting.
    Defaults to k=3 (finding elements appearing > N // 3 times in O(1) extra space).
    """
    if not nums or k < 2:
        return []
    candidates: dict[int, int] = {}
    for num in nums:
        if num in candidates:
            candidates[num] += 1
        elif len(candidates) < k - 1:
            candidates[num] = 1
        else:
            to_delete = []
            for key in candidates:
                candidates[key] -= 1
                if candidates[key] == 0:
                    to_delete.append(key)
            for key in to_delete:
                del candidates[key]

    threshold = len(nums) // k
    return sorted([cand for cand in candidates if nums.count(cand) > threshold])


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 53: Majority Element Tests")
    print("=" * 50)

    test_cases = [
        ([3, 2, 3], 3),
        ([2, 2, 1, 1, 1, 2, 2], 2),
        ([1], 1),
        ([6, 6, 6, 7, 7], 6),
    ]

    for nums, expected in test_cases:
        assert majority_element_boyer_moore(nums) == expected
        assert majority_element_dict(nums) == expected
    assert elements_appearing_more_than_n_over_k([1, 1, 1, 3, 3, 2, 2, 2], 3) == [1, 2]
    assert boyer_moore_generalized_n_over_k([1, 1, 1, 3, 3, 2, 2, 2], 3) == [1, 2]
    assert boyer_moore_generalized_n_over_k([3, 2, 3], 3) == [3]

    print("[PASS] All Majority Element tests passed successfully!")
