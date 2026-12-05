"""
Problem 64: Symmetric Difference of Two Lists
Difficulty: Beginner / Easy

Problem Statement:
Given two lists, find their symmetric difference: the set of elements
that are in either of the lists, but NOT in both.
Return the result as a sorted list with unique items.
Example: list1 = [1, 2, 3, 4], list2 = [3, 4, 5, 6]
         -> [1, 2, 5, 6]

Concepts:
- Set symmetric difference operator (^)
- Multiset symmetric difference accounting for multiplicities
- Generalized k-list XOR symmetric difference
"""

from collections import Counter
from typing import List


def symmetric_difference(list1: List[int], list2: List[int]) -> List[int]:
    """Return sorted unique elements present in either list1 or list2, but not both."""
    return sorted(set(list1) ^ set(list2))


def multiset_symmetric_difference(list1: list, list2: list) -> list:
    """Return symmetric difference for multisets accounting for counts."""
    c1, c2 = Counter(list1), Counter(list2)
    diff = []
    for k in (c1.keys() | c2.keys()):
        count = abs(c1[k] - c2[k])
        diff.extend([k] * count)
    return sorted(diff)


def symmetric_difference_multiple(lists: List[List[int]]) -> List[int]:
    """
    Compute generalized symmetric difference across k lists:
    returns sorted elements belonging to an odd number of the input sets.
    """
    result_set: set[int] = set()
    for lst in lists:
        result_set ^= set(lst)
    return sorted(result_set)


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 64: Symmetric Difference Tests")
    print("=" * 50)

    test_cases = [
        ([1, 2, 3, 4], [3, 4, 5, 6], [1, 2, 5, 6]),
        ([1, 2], [1, 2], []),
        ([], [1, 2], [1, 2]),
        ([1, 2, 3], [], [1, 2, 3]),
        ([10, 20, 30], [20, 40], [10, 30, 40]),
    ]

    for l1, l2, expected in test_cases:
        res = symmetric_difference(l1, l2)
        assert res == expected, f"Failed for {l1}, {l2}"
    assert multiset_symmetric_difference([1, 1, 2], [1, 2, 2]) == [1, 2]
    assert symmetric_difference_multiple([[1, 2, 3], [2, 3, 4], [3, 4, 5]]) == [1, 3, 5]

    print("[PASS] All Symmetric Difference tests passed successfully!")
