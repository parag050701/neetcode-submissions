class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        max_sofar = nums[-1]
        min_sofar = nums[-1]
        best = nums[-1]
        for i in range(len(nums)-2, -1, -1):
            temp1 = max_sofar
            temp2 = min_sofar
            max_sofar = max(max_sofar*nums[i], nums[i], min_sofar*nums[i])
            min_sofar = min(min_sofar*nums[i], nums[i], temp1*nums[i])
            best = max(best, temp1, temp2, max_sofar, min_sofar, temp1*nums[i], temp2*nums[i])
        return best