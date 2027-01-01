# Sort Colors (LeetCode 75), Dutch national flag
# One pass with three pointers: everything left of low is 0,
# everything right of high is 2, mid scans the unknown middle.
# Time O(n), space O(1), sorts in place.

def sort_colors(nums):
    low = mid = 0
    high = len(nums) - 1
    while mid <= high:
        if nums[mid] == 0:
            nums[low], nums[mid] = nums[mid], nums[low]
            low += 1
            mid += 1
        elif nums[mid] == 2:
            nums[mid], nums[high] = nums[high], nums[mid]
            high -= 1
            # do not advance mid: swapped-in value is unchecked
        else:
            mid += 1
    return nums


if __name__ == "__main__":
    assert sort_colors([2, 0, 2, 1, 1, 0]) == [0, 0, 1, 1, 2, 2]
    print("ok")
