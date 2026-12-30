class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        
        # n = len(coins)
        dp = [amount+1]*(amount+1)
        dp[0] = 0
        for i in range(1, len(dp)):
            for cointype in coins:
                if i>=cointype:
                    dp[i] = min(dp[i], dp[i-cointype]+1)
            # print(dp)
        if dp[-1]<=amount:
            return dp[-1]
        else: return -1