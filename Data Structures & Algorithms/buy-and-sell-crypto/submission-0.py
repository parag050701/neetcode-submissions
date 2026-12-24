class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        i = 0
        count = 0
        minimum = float('inf') 
        for i in range(len(prices)):
            minimum = min(prices[i], minimum)
            profit = prices[i] - minimum
            count = max(count, profit)
            if count < 0:
                return 0
        return count
