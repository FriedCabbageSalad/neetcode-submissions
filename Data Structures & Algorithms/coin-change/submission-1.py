class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        n = len(coins)
        memo = [amount + 1] * (amount + 1)
        memo[0] = 0

        for amt in range(1, amount + 1):
            for coin in coins:
                if amt - coin >= 0:
                    memo[amt] = min(memo[amt - coin] + 1, memo[amt])
        
        if memo[amount] == amount + 1:
            return -1
        return memo[amount]
                    