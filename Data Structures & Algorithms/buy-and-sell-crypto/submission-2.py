class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        minimum = float('inf')
        max_profit = 0
        for i, price in enumerate(prices):
            minimum = min(minimum, price)
            max_profit = max(max_profit, price - minimum)
        return max_profit