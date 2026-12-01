"""
Problem 34: Convert Number to Words (1 to 999)
Difficulty: Beginner / Easy

Problem Statement:
Given a positive integer from 1 to 999, convert it to its English word representation.
Examples:
  15  -> "fifteen"
  42  -> "forty two"
  100 -> "one hundred"
  356 -> "three hundred fifty six"

Concepts:
- Lookup tables (lists and dictionaries)
- Integer division // and modulo % to extract hundreds/tens/ones digits
- Inverse English word parsing
"""

ONES = [
    "", "one", "two", "three", "four", "five", "six", "seven",
    "eight", "nine", "ten", "eleven", "twelve", "thirteen", "fourteen",
    "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"
]

TENS = [
    "", "", "twenty", "thirty", "forty", "fifty",
    "sixty", "seventy", "eighty", "ninety"
]


def number_to_words(n: int) -> str:
    """Convert integer 1-999 to English words."""
    if n <= 0 or n > 999:
        raise ValueError("Input must be between 1 and 999.")

    parts = []

    if n >= 100:
        parts.append(ONES[n // 100] + " hundred")
        n %= 100

    if n >= 20:
        tens_word = TENS[n // 10]
        ones_word = ONES[n % 10]
        parts.append((tens_word + " " + ones_word).strip())
    elif n > 0:
        parts.append(ONES[n])

    return " ".join(parts)


def number_to_words_extended(num: int) -> str:
    """Extended number to words supporting zero, negative numbers, and thousands."""
    if num == 0:
        return "zero"
    if num < 0:
        return f"minus {number_to_words_extended(-num)}"
    if num >= 1000:
        thousands = num // 1000
        rem = num % 1000
        t_word = f"{number_to_words(thousands)} thousand"
        return f"{t_word} {number_to_words(rem)}" if rem else t_word
    return number_to_words(num)


def words_to_number(text: str) -> int:
    """Parse English number words (0..999999) back into an integer."""
    word_map = {w: i for i, w in enumerate(ONES) if w}
    word_map["zero"] = 0
    for i, w in enumerate(TENS):
        if w:
            word_map[w] = i * 10

    tokens = text.lower().strip().split()
    if not tokens:
        raise ValueError("Empty input")
    negative = False
    if tokens[0] == "minus":
        negative = True
        tokens = tokens[1:]

    total = 0
    current = 0
    for tok in tokens:
        if tok == "hundred":
            current *= 100
        elif tok == "thousand":
            total += current * 1000
            current = 0
        elif tok in word_map:
            current += word_map[tok]
        else:
            raise ValueError(f"Unknown number word: {tok}")

    result = total + current
    return -result if negative else result


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 34: Number to Words Tests")
    print("=" * 50)

    test_cases = [
        (1, "one"),
        (15, "fifteen"),
        (20, "twenty"),
        (42, "forty two"),
        (100, "one hundred"),
        (115, "one hundred fifteen"),
        (356, "three hundred fifty six"),
        (999, "nine hundred ninety nine"),
    ]

    for num, expected in test_cases:
        res = number_to_words(num)
        assert res == expected, f"Failed for {num}: got '{res}'"
        assert words_to_number(res) == num
    assert number_to_words_extended(0) == "zero"
    assert number_to_words_extended(-42) == "minus forty two"
    assert number_to_words_extended(1000) == "one thousand"
    assert number_to_words_extended(2026) == "two thousand twenty six"
    assert words_to_number("two thousand twenty six") == 2026
    assert words_to_number("minus forty two") == -42

    print("[PASS] All Number to Words tests passed successfully!")
