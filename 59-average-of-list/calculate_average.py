"""
Problem 59: Calculate Average of Numbers
Difficulty: Beginner / Easy

Problem Statement:
Given a list of numbers, calculate and return their arithmetic mean (average).
Raise ValueError if the list is empty.
Example: [10, 20, 30, 40, 50] -> 30.0

Concepts:
- Arithmetic mean, median, weighted mean, and trimmed mean
- Empty list & zero weight validation
"""

from typing import List


def calculate_average(nums: List[int | float]) -> float:
    """Calculate the arithmetic mean of a list of numbers."""
    if not nums:
        raise ValueError("Cannot calculate average of an empty list.")
    return sum(nums) / len(nums)


def calculate_median(numbers: list[int | float]) -> float:
    """Calculate the median of a list of numbers."""
    if not numbers:
        return 0.0
    s = sorted(numbers)
    n = len(s)
    mid = n // 2
    return float(s[mid]) if n % 2 != 0 else (s[mid - 1] + s[mid]) / 2.0


def weighted_average(values: List[float], weights: List[float]) -> float:
    """Compute weighted arithmetic mean sum(v*w) / sum(w)."""
    if not values or len(values) != len(weights):
        raise ValueError("Values and weights must be non-empty and of equal length.")
    total_weight = sum(weights)
    if total_weight == 0:
        raise ValueError("Total weight cannot be zero.")
    return sum(v * w for v, w in zip(values, weights)) / total_weight


def trimmed_mean(numbers: List[float], trim_fraction: float = 0.1) -> float:
    """Compute mean after discarding trim_fraction from both sorted ends."""
    if not numbers or not (0.0 <= trim_fraction < 0.5):
        raise ValueError("Invalid list or trim_fraction.")
    s = sorted(numbers)
    cut = int(len(s) * trim_fraction)
    trimmed = s[cut:len(s) - cut] if cut > 0 else s
    return sum(trimmed) / len(trimmed)


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 59: Average of List Tests")
    print("=" * 50)

    test_cases = [
        ([10, 20, 30, 40, 50], 30.0),
        ([1, 2, 3, 4], 2.5),
        ([5], 5.0),
        ([0, 0, 0], 0.0),
        ([-10, 10], 0.0),
    ]

    for nums, expected in test_cases:
        assert calculate_average(nums) == expected, f"Failed for {nums}"
    assert calculate_median([1, 3, 2]) == 2.0
    assert calculate_median([1, 2, 3, 4]) == 2.5

    assert weighted_average([80, 90, 100], [0.2, 0.3, 0.5]) == 93.0
    # 10 items sorted: cut 10% = 1 item from each end ([1, ..., 100] -> [2..9])
    assert trimmed_mean([1, 2, 3, 4, 5, 6, 7, 8, 9, 100], 0.1) == 5.5

    print("[PASS] All Average of List tests passed successfully!")
