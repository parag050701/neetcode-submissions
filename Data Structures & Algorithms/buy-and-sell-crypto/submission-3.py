class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        x = prices[0]
        max_profit = 0
        for i in range(1, len(prices)):
            if prices[i] > x:
                profit = prices[i] - x
                max_profit = max(profit, max_profit)
            else:
                x = prices[i]
        return max_profit