"""Pattern 12: dynamic programming. Worked problem: Coin Change."""


def coin_change(coins, amount):
    """Return the fewest coins that make amount, or -1 if impossible."""
    unreachable = amount + 1        # more than any real answer
    dp = [0] + [unreachable] * amount
    for a in range(1, amount + 1):
        for c in coins:
            if c <= a and dp[a - c] + 1 < dp[a]:
                dp[a] = dp[a - c] + 1
    return dp[amount] if dp[amount] != unreachable else -1


def count_ways(coins, amount):
    """Return how many combinations of coins make amount."""
    ways = [1] + [0] * amount       # one way to make zero: no coins
    for c in coins:                 # coin outside: order does not count
        for a in range(c, amount + 1):
            ways[a] += ways[a - c]
    return ways[amount]
