"""Check whether two strings are anagrams, ignoring case and spaces."""
from collections import Counter


def is_anagram(a: str, b: str) -> bool:
    clean = lambda s: Counter(ch for ch in s.lower() if ch.isalnum())
    return clean(a) == clean(b)


if __name__ == "__main__":
    print(is_anagram("Listen", "Silent"))  # True
    print(is_anagram("hello", "world"))  # False
