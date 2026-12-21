"""Count how often each item appears, keeping first-seen order."""


def frequency_counter(items):
    counts = {}
    for item in items:
        counts[item] = counts.get(item, 0) + 1
    return counts


if __name__ == "__main__":
    print(frequency_counter(["a", "b", "a", "c", "b", "a"]))
    # {'a': 3, 'b': 2, 'c': 1}
