# Kth distinct string: count frequencies, then walk in order
# and return the kth string that appears exactly once.
from collections import Counter

def kth_distinct(arr, k):
    counts = Counter(arr)
    seen = 0
    for s in arr:
        if counts[s] == 1:
            seen += 1
            if seen == k:
                return s
    return ''

if __name__ == '__main__':
    print(kth_distinct(['d', 'b', 'c', 'b', 'c', 'a'], 2))  # a
