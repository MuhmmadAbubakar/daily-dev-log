# Search a 2D Matrix (LeetCode 74)
# Rows are sorted and each row starts after the previous row ends,
# so the whole matrix behaves like one sorted array.
# Map a flat index i to matrix[i // cols][i % cols] and binary search.
# Time O(log(m*n)), space O(1).

def search_matrix(matrix, target):
    if not matrix or not matrix[0]:
        return False
    rows, cols = len(matrix), len(matrix[0])
    lo, hi = 0, rows * cols - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        value = matrix[mid // cols][mid % cols]
        if value == target:
            return True
        if value < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return False


if __name__ == "__main__":
    grid = [[1, 3, 5], [7, 9, 11], [13, 15, 17]]
    assert search_matrix(grid, 9)
    assert not search_matrix(grid, 10)
    print("ok")
