"""Fewest coins to make an amount, bottom-up dynamic programming."""

def coin_change(coins, amount):
    unreachable = amount + 1
    dp = [0] + [unreachable] * amount
    for total in range(1, amount + 1):
        for coin in coins:
            if coin <= total:
                dp[total] = min(dp[total], dp[total - coin] + 1)
    return dp[amount] if dp[amount] != unreachable else -1
