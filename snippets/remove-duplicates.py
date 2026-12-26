# Remove duplicates from a sorted list in place.
# Keep a slow pointer for the last unique value found.

def remove_duplicates(nums):
    if not nums:
        return 0
    slow = 0
    for fast in range(1, len(nums)):
        if nums[fast] != nums[slow]:
            slow += 1
            nums[slow] = nums[fast]
    return slow + 1


if __name__ == "__main__":
    data = [0, 0, 1, 1, 1, 2, 2, 3]
    count = remove_duplicates(data)
    print(count, data[:count])  # 4 [0, 1, 2, 3]
