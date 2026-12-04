"""
Problem 44: Temperature Converter (Celsius, Fahrenheit, Kelvin, Rankine)
Difficulty: Beginner / Easy

Problem Statement:
Convert temperatures between Celsius (C), Fahrenheit (F), Kelvin (K), and Rankine (R).
Formulas:
- C to F: (C * 9/5) + 32
- F to C: (F - 32) * 5/9
- C to K: C + 273.15
- K to C: K - 273.15
- R to C: (R - 491.67) * 5/9

Concepts:
- Floating point arithmetic and rounding
- Function modularity
- Dictionary dispatch or conditional conversion
"""


def celsius_to_fahrenheit(c: float) -> float:
    return round((c * 9 / 5) + 32, 2)


def fahrenheit_to_celsius(f: float) -> float:
    return round((f - 32) * 5 / 9, 2)


def celsius_to_kelvin(c: float) -> float:
    return round(c + 273.15, 2)


def kelvin_to_celsius(k: float) -> float:
    return round(k - 273.15, 2)


def celsius_to_rankine(c: float) -> float:
    """Convert Celsius to Rankine scale."""
    return round((c + 273.15) * 9 / 5, 2)


def convert_temperature(val: float, from_unit: str, to_unit: str) -> float:
    """Convert temperature across C, F, K, and R units."""
    u1, u2 = from_unit.upper(), to_unit.upper()
    valid = {"C", "F", "K", "R"}
    if u1 not in valid or u2 not in valid:
        raise ValueError(f"Unsupported unit: {from_unit} -> {to_unit}")
    if u1 == u2:
        return round(val, 2)

    if u1 == "C":
        c = val
    elif u1 == "F":
        c = (val - 32) * 5 / 9
    elif u1 == "K":
        c = val - 273.15
    else:
        c = (val - 491.67) * 5 / 9

    if u2 == "C":
        res = c
    elif u2 == "F":
        res = c * 9 / 5 + 32
    elif u2 == "K":
        res = c + 273.15
    else:
        res = (c + 273.15) * 9 / 5
    return round(res, 2)


def convert_temperature_batch(values: list[float], from_unit: str, to_unit: str) -> list[float]:
    """Convert a list of temperature readings from one scale to another."""
    return [convert_temperature(v, from_unit, to_unit) for v in values]


if __name__ == "__main__":
    print("=" * 50)
    print("Running Problem 44: Temperature Converter Tests")
    print("=" * 50)

    assert celsius_to_fahrenheit(0) == 32.0
    assert celsius_to_fahrenheit(100) == 212.0
    assert fahrenheit_to_celsius(32) == 0.0
    assert fahrenheit_to_celsius(212) == 100.0
    assert celsius_to_kelvin(0) == 273.15
    assert kelvin_to_celsius(273.15) == 0.0
    assert celsius_to_rankine(0) == 491.67

    assert convert_temperature(100, "C", "F") == 212.0
    assert convert_temperature(32, "F", "C") == 0.0
    assert convert_temperature(0, "C", "K") == 273.15
    assert convert_temperature(491.67, "R", "C") == 0.0
    assert convert_temperature_batch([0, 100], "C", "F") == [32.0, 212.0]

    print("[PASS] All Temperature Converter tests passed successfully!")
