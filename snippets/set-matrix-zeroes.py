"""Use the first row and column as markers for which rows and
columns to zero. O(m*n) time, O(1) extra space."""

def set_zeroes(matrix):
    rows, cols = len(matrix), len(matrix[0])
    first_row_zero = any(v == 0 for v in matrix[0])
    first_col_zero = any(matrix[r][0] == 0 for r in range(rows))
    for r in range(1, rows):
        for c in range(1, cols):
            if matrix[r][c] == 0:
                matrix[r][0] = 0
                matrix[0][c] = 0
    for r in range(1, rows):
        for c in range(1, cols):
            if matrix[r][0] == 0 or matrix[0][c] == 0:
                matrix[r][c] = 0
    if first_row_zero:
        matrix[0] = [0] * cols
    if first_col_zero:
        for r in range(rows):
            matrix[r][0] = 0
    return matrix

if __name__ == "__main__":
    print(set_zeroes([[1,1,1],[1,0,1],[1,1,1]]))
