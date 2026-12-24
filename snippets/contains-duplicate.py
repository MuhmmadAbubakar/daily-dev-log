# A set gives O(1) average lookups, so duplicates show up in one pass.
def contains_duplicate(nums):
    seen = set()
    for n in nums:
        if n in seen:
            return True
        seen.add(n)
    return False
