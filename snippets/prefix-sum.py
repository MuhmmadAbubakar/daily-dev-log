# Prefix sums answer range-sum queries in O(1) after O(n) setup.
def prefix_sums(nums):
    out = [0]
    for n in nums:
        out.append(out[-1] + n)
    return out

def range_sum(prefix, left, right):
    # inclusive left and right
    return prefix[right + 1] - prefix[left]
