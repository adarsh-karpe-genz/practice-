"""
Problem 60: Check if String is a Subsequence
Difficulty: Beginner / Easy

Problem Statement:
Given two strings `s` and `t`, return True if `s` is a subsequence of `t`, or False otherwise.
A subsequence is formed from the original string by deleting some (can be none)
of the characters without disturbing the relative positions of the remaining characters.
Example: s = "abc", t = "ahbgdc" -> True
Example: s = "axc", t = "ahbgdc" -> False

Concepts:
- Two pointers technique O(len(t))
- Subsequence match index extraction
- Dynamic programming distinct subsequence counting
"""


def is_subsequence(s: str, t: str) -> bool:
    """Check if s is a subsequence of t using two pointers."""
    i, j = 0, 0
    while i < len(s) and j < len(t):
        if s[i] == t[j]:
            i += 1
        j += 1
    return i == len(s)


def find_subsequence_indices(s: str, t: str) -> list[int] | None:
    """Return list of indices in t matching characters of s, or None if not subsequence."""
    indices = []
    t_idx = 0
    for ch in s:
        while t_idx < len(t) and t[t_idx] != ch:
            t_idx += 1
        if t_idx == len(t):
            return None
        indices.append(t_idx)
        t_idx += 1
    return indices


def count_distinct_subsequences(s: str, t: str) -> int:
    """
    Count the number of distinct subsequences of t that equal s using DP.
    Time Complexity: O(len(s) * len(t)), Space Complexity: O(len(s)).
    """
    m, n = len(s), len(t)
    dp = [0] * (m + 1)
    dp[0] = 1
    for ch in t:
        for i in range(m, 0, -1):
            if s[i - 1] == ch:
                dp[i] += dp[i - 1]
    return dp[m]


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 60: Check Subsequence Tests")
    print("=" * 50)

    test_cases = [
        ("abc", "ahbgdc", True),
        ("axc", "ahbgdc", False),
        ("", "ahbgdc", True),
        ("b", "c", False),
        ("ace", "abcde", True),
    ]

    for s, t, expected in test_cases:
        assert is_subsequence(s, t) == expected, f"Failed for s='{s}', t='{t}'"
    assert find_subsequence_indices("ace", "abcde") == [0, 2, 4]

    assert count_distinct_subsequences("rabbit", "rabbbit") == 3
    assert count_distinct_subsequences("bag", "babgbag") == 5

    print("[PASS] All Check Subsequence tests passed successfully!")
