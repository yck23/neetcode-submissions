class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        bestbuy = prices[0]
        profit = 0
        for i in range(1, len(prices)):
            bestbuy = min(bestbuy, prices[i])
            profit = max(prices[i]-bestbuy, profit)
            
        return profit