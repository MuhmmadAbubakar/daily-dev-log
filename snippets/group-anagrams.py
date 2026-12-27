# Group words that are anagrams of each other.
# Key idea: sorted letters are the same for every anagram.
from collections import defaultdict

def group_anagrams(words):
    groups = defaultdict(list)
    for word in words:
        groups[tuple(sorted(word))].append(word)
    return list(groups.values())

if __name__ == '__main__':
    print(group_anagrams(['eat', 'tea', 'tan', 'ate', 'nat', 'bat']))
