"""
Problem 42: List Intersection and Union
Difficulty: Beginner / Easy

Problem Statement:
Given two lists, compute:
1. Intersection: elements present in BOTH lists (no duplicates).
2. Union: all unique elements from BOTH lists combined.
Examples:
  list1 = [1, 2, 3, 4, 5]
  list2 = [3, 4, 5, 6, 7]
  Intersection -> [3, 4, 5]
  Union        -> [1, 2, 3, 4, 5, 6, 7]

Concepts:
- Python set operations: & (intersection), | (union)
- Multiset intersection preserving multiplicity
- Sorted output for consistent results
"""

from typing import List
from collections import Counter


def intersection(list1: List[int], list2: List[int]) -> List[int]:
    """Return sorted list of elements common to both lists (no duplicates)."""
    return sorted(set(list1) & set(list2))


def union(list1: List[int], list2: List[int]) -> List[int]:
    """Return sorted list of all unique elements from both lists."""
    return sorted(set(list1) | set(list2))


def symmetric_difference(list1: list, list2: list) -> list:
    """Return elements present in either list but not in both, preserving order."""
    s1, s2 = set(list1), set(list2)
    return [x for x in list1 if x not in s2] + [x for x in list2 if x not in s1]


def multiset_intersection(list1: List[int], list2: List[int]) -> List[int]:
    """Return sorted intersection preserving minimum duplicate multiplicity."""
    counts = Counter(list1) & Counter(list2)
    result = []
    for elem in sorted(counts):
        result.extend([elem] * counts[elem])
    return result


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 42: Intersection & Union Tests")
    print("=" * 50)

    test_cases = [
        ([1, 2, 3, 4, 5], [3, 4, 5, 6, 7], [3, 4, 5], [1, 2, 3, 4, 5, 6, 7]),
        ([1, 1, 2], [2, 2, 3], [2], [1, 2, 3]),
        ([], [1, 2], [], [1, 2]),
        ([5, 6], [], [], [5, 6]),
        ([1, 2], [1, 2], [1, 2], [1, 2]),
    ]

    for l1, l2, exp_inter, exp_union in test_cases:
        res_inter = intersection(l1, l2)
        res_union = union(l1, l2)
        assert res_inter == exp_inter, "Intersection failed"
        assert res_union == exp_union, "Union failed"
    assert symmetric_difference([1, 2, 3], [2, 3, 4]) == [1, 4]
    assert multiset_intersection([1, 2, 2, 1], [2, 2]) == [2, 2]
    assert multiset_intersection([4, 9, 5], [9, 4, 9, 8, 4]) == [4, 9]

    print("[PASS] All Intersection & Union tests passed successfully!")
