# Move all zeroes to the end, keeping the order of other values.
# One write pointer tracks where the next non-zero value belongs.
# Time: O(n). Space: O(1), done in place.


def move_zeroes(nums):
    write = 0
    for value in nums:
        if value != 0:
            nums[write] = value
            write += 1
    while write < len(nums):
        nums[write] = 0
        write += 1
    return nums


if __name__ == "__main__":
    print(move_zeroes([0, 1, 0, 3, 12]))  # [1, 3, 12, 0, 0]
    print(move_zeroes([0, 0, 1]))  # [1, 0, 0]
