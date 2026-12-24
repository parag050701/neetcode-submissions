class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        best = [0] * (len(cost) + 2)
        for i in range(len(cost) - 1, -1, -1):
            best[i] = cost[i] + min(best[i+1], best[i+2])
        return min(best[0], best[1])
