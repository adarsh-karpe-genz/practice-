"""
Problem 50: Binary <-> Decimal Converter
Difficulty: Beginner / Easy

Problem Statement:
Convert positive integers between Binary (Base-2 string) and Decimal (Base-10 int)
without relying solely on built-in bin() / int(..., 2) shortcuts.
Also support generalized arbitrary base conversions up to Base-16.

Concepts:
- Repeated division by 2 and remainder tracking
- Positional binary weights (powers of 2)
- Generalized arbitrary base encoding & decoding
"""


def decimal_to_binary(n: int) -> str:
    """Convert non-negative decimal integer to binary string."""
    if n == 0:
        return "0"
    bits = []
    while n > 0:
        bits.append(str(n % 2))
        n //= 2
    return "".join(reversed(bits))


def binary_to_decimal(b_str: str) -> int:
    """Convert binary string to decimal integer."""
    decimal_val = 0
    for bit in b_str:
        decimal_val = decimal_val * 2 + int(bit)
    return decimal_val


def decimal_to_base(n: int, base: int) -> str:
    """Convert decimal integer to arbitrary base representation (2 <= base <= 16)."""
    if not (2 <= base <= 16):
        raise ValueError("Base must be between 2 and 16.")
    if n == 0:
        return "0"
    digits = "0123456789ABCDEF"
    res = []
    neg = n < 0
    n = abs(n)
    while n > 0:
        res.append(digits[n % base])
        n //= base
    if neg:
        res.append("-")
    return "".join(reversed(res))


def base_to_decimal(num_str: str, base: int) -> int:
    """Convert a string representation in given base (2 <= base <= 16) back to decimal integer."""
    if not (2 <= base <= 16):
        raise ValueError("Base must be between 2 and 16.")
    s = num_str.strip().upper()
    neg = s.startswith("-")
    if neg:
        s = s[1:]
    digits = "0123456789ABCDEF"
    val = 0
    for ch in s:
        digit_val = digits.index(ch)
        if digit_val >= base:
            raise ValueError(f"Invalid digit '{ch}' for base {base}")
        val = val * base + digit_val
    return -val if neg else val


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 50: Binary Decimal Converter Tests")
    print("=" * 50)

    test_cases = [0, 1, 2, 5, 10, 16, 42, 255]

    for num in test_cases:
        b = decimal_to_binary(num)
        d = binary_to_decimal(b)
        assert b == bin(num)[2:], f"Binary conversion failed for {num}"
        assert d == num, f"Decimal roundtrip failed for {num}"
        assert decimal_to_base(num, 2) == b

    assert decimal_to_base(255, 16) == "FF"
    assert base_to_decimal("FF", 16) == 255
    assert base_to_decimal("-1010", 2) == -10
    assert base_to_decimal(decimal_to_base(42, 8), 8) == 42

    print("[PASS] All Binary Decimal Converter tests passed successfully!")
