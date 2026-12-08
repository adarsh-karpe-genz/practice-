"""
Problem 84: Check Happy Number
Difficulty: Beginner / Easy

Problem Statement:
A Happy Number is a number which eventually reaches 1 when replaced
by the sum of the square of each digit repeatedly.
If the process loops endlessly in a cycle which does not include 1, it is unhappy.
Example:
  19 -> 82 -> 68 -> 100 -> 1 (Happy!) -> True

Concepts:
- Sum of squares of digits calculation
- Floyd's cycle detection (Tortoise & Hare) in O(1) space
- Cycle entry detection for unhappy numbers
"""


def next_happy_value(x: int) -> int:
    """Compute sum of squared decimal digits of x."""
    total = 0
    while x > 0:
        d = x % 10
        total += d * d
        x //= 10
    return total


def is_happy(n: int) -> bool:
    """Check if n reaches 1 using Floyd's Tortoise and Hare cycle detection in O(1) space."""
    if n <= 0:
        return False
    slow = n
    fast = next_happy_value(n)
    while fast != 1 and slow != fast:
        slow = next_happy_value(slow)
        fast = next_happy_value(next_happy_value(fast))
    return fast == 1


def happy_path(n: int) -> list[int]:
    """Return the step-by-step sum-of-squares trajectory until reaching 1 or cycling."""
    if n <= 0:
        return []
    path = [n]
    seen = {n}
    curr = n
    while curr != 1:
        curr = next_happy_value(curr)
        path.append(curr)
        if curr in seen:
            break
        seen.add(curr)
    return path


def happy_cycle_entry(n: int) -> int | None:
    """Return the repeating cycle entry value if n is unhappy, or None if n reaches 1."""
    if n <= 0:
        return None
    path = happy_path(n)
    return None if path[-1] == 1 else path[-1]


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 84: Happy Number Tests")
    print("=" * 50)

    test_cases = [
        (19, True),
        (7, True),
        (1, True),
        (2, False),
        (4, False),
    ]

    for num, expected in test_cases:
        assert is_happy(num) == expected, f"Failed for {num}"
    assert happy_path(19)[-1] == 1
    assert happy_cycle_entry(19) is None
    assert happy_cycle_entry(2) == 4  # 2 -> 4 -> 16 -> 37 -> 58 -> 89 -> 145 -> 42 -> 20 -> 4

    print("[PASS] All Happy Number tests passed successfully!")
