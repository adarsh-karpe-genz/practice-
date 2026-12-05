"""
Problem 67: Difference Between Two Lists
Difficulty: Beginner / Easy

Problem Statement:
Given two lists A and B, find the difference (A - B): elements that are present
in list A but NOT in list B, returned as a sorted list without duplicates.
Example: A = [1, 2, 3, 4, 5], B = [2, 4, 6] -> [1, 3, 5]

Concepts:
- Set difference (-)
- Multiset subtraction using Counter
- Order-preserving difference using O(1) lookup set
"""

from collections import Counter
from typing import List, Any


def list_difference(a: List[int], b: List[int]) -> List[int]:
    """Find unique elements in a that are not in b."""
    return sorted(set(a) - set(b))


def list_difference_multiset(a: list, b: list) -> list:
    """Subtract items of b from a one-by-one preserving exact remaining duplicates."""
    b_counts = Counter(b)
    res = []
    for item in a:
        if b_counts[item] > 0:
            b_counts[item] -= 1
        else:
            res.append(item)
    return res


def order_preserving_difference(a: List[Any], b: List[Any]) -> List[Any]:
    """Return elements of a not present in b while preserving a's original order and multiplicity."""
    b_set = set(b)
    return [item for item in a if item not in b_set]


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 67: List Difference Tests")
    print("=" * 50)

    test_cases = [
        ([1, 2, 3, 4, 5], [2, 4, 6], [1, 3, 5]),
        ([1, 2, 3], [1, 2, 3], []),
        ([], [1, 2], []),
        ([1, 2, 3], [], [1, 2, 3]),
        ([5, 5, 6, 7], [6], [5, 7]),
    ]

    for a, b, expected in test_cases:
        res = list_difference(a, b)
        assert res == expected, f"Failed for A={a}, B={b}"
    assert list_difference_multiset([1, 2, 2, 3], [2]) == [1, 2, 3]
    assert order_preserving_difference([5, 2, 5, 1, 3], [2, 3]) == [5, 5, 1]

    print("[PASS] All List Difference tests passed successfully!")
