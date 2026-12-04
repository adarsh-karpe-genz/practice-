"""
Problem 58: Check if Two Lists / Sets are Disjoint
Difficulty: Beginner / Easy

Problem Statement:
Given two lists, determine if they are disjoint (i.e., have NO elements in common).
Example: [1, 2, 3] and [4, 5, 6] -> True
Example: [1, 2, 3] and [3, 4, 5] -> False

Concepts:
- Set disjoint check `set1.isdisjoint(set2)`
- Mutually disjoint verification over collections
- Pairwise overlap diagnostic reporter
"""

from typing import List, Any


def are_disjoint(list1: List[Any], list2: List[Any]) -> bool:
    """Check if two lists share no common elements."""
    set1 = set(list1)
    return set1.isdisjoint(list2)


def are_mutually_disjoint(sets: list[set | list]) -> bool:
    """Return True if all sets in collection are mutually disjoint."""
    seen = set()
    for s in sets:
        for item in s:
            if item in seen:
                return False
            seen.add(item)
    return True


def find_overlapping_pairs(collections: List[List[Any]]) -> List[tuple[int, int]]:
    """Return pairs of 0-based indices (i, j) where collections[i] and collections[j] overlap."""
    overlaps = []
    sets = [set(c) for c in collections]
    n = len(sets)
    for i in range(n):
        for j in range(i + 1, n):
            if not sets[i].isdisjoint(sets[j]):
                overlaps.append((i, j))
    return overlaps


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 58: Disjoint Sets Tests")
    print("=" * 50)

    test_cases = [
        ([1, 2, 3], [4, 5, 6], True),
        ([1, 2, 3], [3, 4, 5], False),
        ([], [1, 2], True),
        (["a", "b"], ["c", "d"], True),
        (["apple", "banana"], ["banana", "orange"], False),
    ]

    for l1, l2, expected in test_cases:
        res = are_disjoint(l1, l2)
        assert res == expected, f"Failed for {l1}, {l2}"
    assert are_mutually_disjoint([[1, 2], [3, 4], [5, 6]]) is True
    assert are_mutually_disjoint([[1, 2], [2, 3], [4, 5]]) is False
    assert find_overlapping_pairs([[1, 2], [2, 3], [4, 5], [3, 5]]) == [(0, 1), (1, 3), (2, 3)]

    print("[PASS] All Disjoint Sets tests passed successfully!")
