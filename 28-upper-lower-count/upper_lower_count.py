"""
Problem 28: Count Uppercase and Lowercase Letters in a String
Difficulty: Beginner / Easy

Problem Statement:
Given a string, count the number of uppercase letters (A-Z) and
lowercase letters (a-z) separately. Ignore digits, spaces, and symbols.
Example: "Hello World! 123" -> {'uppercase': 2, 'lowercase': 8}

Concepts:
- String methods: .isupper(), .islower(), .isalpha()
- Dictionary to aggregate counts
- Iteration over characters
"""

from typing import Dict


def count_case(text: str) -> Dict[str, int]:
    """Count uppercase and lowercase alphabetic characters in a string."""
    counts = {"uppercase": 0, "lowercase": 0}
    for char in text:
        if char.isupper():
            counts["uppercase"] += 1
        elif char.islower():
            counts["lowercase"] += 1
    return counts


def count_detailed_categories(s: str) -> dict[str, int]:
    """Count uppercase, lowercase, digits, whitespace, and special punctuation."""
    stats = {"uppercase": 0, "lowercase": 0, "digits": 0, "spaces": 0, "special": 0}
    for ch in s:
        if ch.isupper():
            stats["uppercase"] += 1
        elif ch.islower():
            stats["lowercase"] += 1
        elif ch.isdigit():
            stats["digits"] += 1
        elif ch.isspace():
            stats["spaces"] += 1
        else:
            stats["special"] += 1
    return stats


def swap_case_manual(text: str) -> str:
    """Toggle case of ASCII alphabetic characters using ord/chr offset."""
    result = []
    for ch in text:
        if "a" <= ch <= "z":
            result.append(chr(ord(ch) - 32))
        elif "A" <= ch <= "Z":
            result.append(chr(ord(ch) + 32))
        else:
            result.append(ch)
    return "".join(result)


def uppercase_ratio(text: str) -> float:
    """Return proportion of alphabetic characters that are uppercase."""
    counts = count_case(text)
    total_alpha = counts["uppercase"] + counts["lowercase"]
    if total_alpha == 0:
        return 0.0
    return round(counts["uppercase"] / total_alpha, 4)


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 28: Upper/Lower Count Tests")
    print("=" * 50)

    test_cases = [
        ("Hello World! 123", {"uppercase": 2, "lowercase": 8}),
        ("PYTHON", {"uppercase": 6, "lowercase": 0}),
        ("python", {"uppercase": 0, "lowercase": 6}),
        ("12345!@#", {"uppercase": 0, "lowercase": 0}),
        ("", {"uppercase": 0, "lowercase": 0}),
        ("AbCdEf", {"uppercase": 3, "lowercase": 3}),
    ]

    for s, expected in test_cases:
        res = count_case(s)
        assert res == expected, f"Failed for '{s}'"
    d_stats = count_detailed_categories("Hello 123!")
    assert d_stats["uppercase"] == 1 and d_stats["lowercase"] == 4 and d_stats["digits"] == 3

    assert swap_case_manual("Hello World! 123") == "hELLO wORLD! 123"
    assert uppercase_ratio("Hello World! 123") == 0.2
    assert uppercase_ratio("12345") == 0.0

    print("[PASS] All Upper/Lower Count tests passed successfully!")
