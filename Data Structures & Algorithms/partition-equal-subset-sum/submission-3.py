class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        if sum(nums)%2 != 0:
            return False
        target = sum(nums)//2
        dp = [False] * (target +1)
        dp[0] = True
        for num in nums:
            for a in range(target,num - 1, -1):
                if dp[a-num] == True:
                    dp[a] = True
        return dp[target]