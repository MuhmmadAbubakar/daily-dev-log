# Top k most frequent values.
# Count with a dict, then sort the distinct values by count.
# Time: O(n log n) in the worst case. Space: O(n).
from collections import Counter


def top_k_frequent(nums, k):
    counts = Counter(nums)
    ranked = sorted(counts, key=lambda value: counts[value], reverse=True)
    return ranked[:k]


if __name__ == "__main__":
    print(top_k_frequent([1, 1, 1, 2, 2, 3], 2))  # [1, 2]
    print(top_k_frequent([4, 4, 5, 5, 5, 6], 1))  # [5]
