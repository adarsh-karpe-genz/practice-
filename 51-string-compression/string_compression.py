"""
Problem 51: String Compression (Run-Length Encoding)
Difficulty: Beginner / Easy

Problem Statement:
Implement basic string compression using the counts of repeated characters.
Example: "aabcccccaaa" -> "a2b1c5a3"
If the compressed string is not shorter than the original, smart mode returns original.

Concepts:
- Consecutive character frequency counting
- Loop tracking of previous char and count
- Inverse decompression & compression ratio calculation
"""

import re


def compress_string(text: str) -> str:
    """Perform run-length compression on string."""
    if not text:
        return ""

    compressed = []
    count = 1

    for i in range(1, len(text)):
        if text[i] == text[i - 1]:
            count += 1
        else:
            compressed.append(f"{text[i - 1]}{count}")
            count = 1

    compressed.append(f"{text[-1]}{count}")
    return "".join(compressed)


def decompress_string(compressed: str) -> str:
    """Inverse of compress_string: decode run-length pairs like 'a2b3' into 'aabbb'."""
    tokens = re.findall(r'([a-zA-Z])(\d+)', compressed)
    return "".join(ch * int(count) for ch, count in tokens)


def smart_compress(text: str) -> str:
    """Return compressed form only if strictly shorter than original text."""
    compressed = compress_string(text)
    return compressed if len(compressed) < len(text) else text


def compression_ratio(text: str) -> float:
    """Compute compressed length divided by original length."""
    if not text:
        return 1.0
    return round(len(compress_string(text)) / len(text), 4)


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 51: String Compression Tests")
    print("=" * 50)

    test_cases = [
        ("aabcccccaaa", "a2b1c5a3"),
        ("abcd", "a1b1c1d1"),
        ("aaaa", "a4"),
        ("", ""),
        ("a", "a1"),
    ]

    for s, expected in test_cases:
        res = compress_string(s)
        assert res == expected, f"Failed for '{s}'"
    assert decompress_string("a3b2c1") == "aaabbc"
    assert smart_compress("aabcccccaaa") == "a2b1c5a3"
    assert smart_compress("abcd") == "abcd"
    assert compression_ratio("aaaa") == 0.5

    print("[PASS] All String Compression tests passed successfully!")
