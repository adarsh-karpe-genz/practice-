"""
Problem 63: Find First Non-Repeating Character
Difficulty: Beginner / Easy

Problem Statement:
Given a string, find and return the first non-repeating character.
If every character repeats or the string is empty, return None.
Example: "swiss" -> 'w'
Example: "aabbcc" -> None

Concepts:
- Frequency map with dict or collections.Counter
- Two-pass traversal: first to count, second to find first with count 1
- Collecting all unique non-repeating characters in order
"""

from collections import Counter
from typing import Optional


def first_non_repeating_char(s: str) -> Optional[str]:
    """Find the first character that appears exactly once."""
    counts = Counter(s)
    for ch in s:
        if counts[ch] == 1:
            return ch
    return None


def first_unique_char_index(s: str) -> int:
    """Return 0-based index of first non-repeating character, or -1 if none exists."""
    counts = Counter(s)
    for i, ch in enumerate(s):
        if counts[ch] == 1:
            return i
    return -1


def all_unique_chars_in_order(s: str) -> list[str]:
    """Return all non-repeating characters in their original order of appearance."""
    counts = Counter(s)
    return [ch for ch in s if counts[ch] == 1]


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 63: First Non-Repeating Char Tests")
    print("=" * 50)

    test_cases = [
        ("swiss", "w"),
        ("aabbcc", None),
        ("leetcode", "l"),
        ("loveleetcode", "v"),
        ("", None),
        ("z", "z"),
    ]

    for s, expected in test_cases:
        res = first_non_repeating_char(s)
        assert res == expected, f"Failed for '{s}'"
    assert first_unique_char_index("leetcode") == 0
    assert first_unique_char_index("loveleetcode") == 2
    assert first_unique_char_index("aabb") == -1
    assert all_unique_chars_in_order("loveleetcode") == ["v", "t", "c", "d"]

    print("[PASS] All First Non-Repeating Char tests passed successfully!")
