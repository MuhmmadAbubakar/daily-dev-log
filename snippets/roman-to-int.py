# Convert a Roman numeral to an integer.
# A smaller value before a larger one is subtracted,
# otherwise values are added.
# Time: O(n). Space: O(1).

VALUES = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}


def roman_to_int(s):
    total = 0
    for i, ch in enumerate(s):
        value = VALUES[ch]
        if i + 1 < len(s) and value < VALUES[s[i + 1]]:
            total -= value
        else:
            total += value
    return total


if __name__ == "__main__":
    print(roman_to_int("III"))  # 3
    print(roman_to_int("LVIII"))  # 58
    print(roman_to_int("MCMXCIV"))  # 1994
