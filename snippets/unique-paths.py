"""Grid DP. Paths to a cell are paths from above plus paths from
the left. One row of memory is enough. O(m*n) time, O(n) space."""

def unique_paths(m, n):
    row = [1] * n
    for _ in range(1, m):
        for col in range(1, n):
            row[col] += row[col - 1]
    return row[-1]

if __name__ == "__main__":
    print(unique_paths(3, 7))  # 28
