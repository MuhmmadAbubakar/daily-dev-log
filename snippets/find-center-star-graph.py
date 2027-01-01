# Find Center of Star Graph (LeetCode 1791)
# In a star graph the center appears in every edge.
# So the center is whichever node the first two edges share.
# Time O(1), space O(1).

def find_center(edges):
    a, b = edges[0]
    c, d = edges[1]
    return a if a in (c, d) else b


if __name__ == "__main__":
    assert find_center([[1, 2], [2, 3], [4, 2]]) == 2
    assert find_center([[1, 2], [5, 1], [1, 3], [1, 4]]) == 1
    print("ok")
