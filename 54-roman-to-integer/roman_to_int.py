"""
Problem 54: Roman Numeral to Integer Converter
Difficulty: Beginner / Easy

Problem Statement:
Given a Roman numeral string, convert it to an integer.
Roman numerals are represented by seven different symbols:
  I (1), V (5), X (10), L (50), C (100), D (500), M (1000).
If a smaller numeral appears before a larger numeral, the value is subtracted (e.g. IV = 4, IX = 9).
Examples:
  "III"     -> 3
  "LVIII"   -> 58
  "MCMXCIV" -> 1994

Concepts:
- Dictionary mapping
- Subtractive notation condition: val[i] < val[i+1]
- Canonical Roman numeral validation
"""

ROMAN_MAP = {
    'I': 1, 'V': 5, 'X': 10, 'L': 50,
    'C': 100, 'D': 500, 'M': 1000
}


def roman_to_int(s: str) -> int:
    """Convert a Roman numeral string to an integer."""
    total = 0
    n = len(s)

    for i in range(n):
        current_val = ROMAN_MAP[s[i]]
        if i + 1 < n and current_val < ROMAN_MAP[s[i + 1]]:
            total -= current_val
        else:
            total += current_val

    return total


def int_to_roman(num: int) -> str:
    """Convert integer to Roman numeral string."""
    val_map = [
        (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
        (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
        (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")
    ]
    roman = []
    for val, sym in val_map:
        while num >= val:
            roman.append(sym)
            num -= val
    return "".join(roman)


def is_valid_roman(s: str) -> bool:
    """Validate whether s is a canonical Roman numeral in [1, 3999]."""
    if not s or any(ch not in ROMAN_MAP for ch in s):
        return False
    val = roman_to_int(s)
    if not (1 <= val <= 3999):
        return False
    return int_to_roman(val) == s


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 54: Roman to Integer Tests")
    print("=" * 50)

    test_cases = [
        ("III", 3),
        ("IV", 4),
        ("IX", 9),
        ("LVIII", 58),
        ("MCMXCIV", 1994),
        ("CDXLIV", 444),
        ("XL", 40),
        ("XC", 90),
    ]

    for roman, expected in test_cases:
        res = roman_to_int(roman)
        assert res == expected, f"Failed for {roman}"
        assert int_to_roman(expected) == roman
        assert is_valid_roman(roman) is True

    assert is_valid_roman("IIII") is False
    assert is_valid_roman("IC") is False
    assert is_valid_roman("ABC") is False

    print("[PASS] All Roman to Integer tests passed successfully!")
