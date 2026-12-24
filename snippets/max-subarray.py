# Kadane's algorithm: largest sum of a contiguous subarray in O(n).
# Keep the best ending here; restart when it goes negative.
def max_subarray(nums):
    best = current = nums[0]
    for n in nums[1:]:
        current = max(n, current + n)
        best = max(best, current)
    return best

if __name__ == '__main__':
    print(max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]))  # 6
