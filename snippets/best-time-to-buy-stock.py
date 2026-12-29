"""Track the lowest price seen so far. Profit today is price minus
that low, so one pass is enough. O(n) time, O(1) space."""

def max_profit(prices):
    low = float('inf')
    best = 0
    for price in prices:
        low = min(low, price)
        best = max(best, price - low)
    return best

if __name__ == "__main__":
    print(max_profit([7, 1, 5, 3, 6, 4]))  # 5
