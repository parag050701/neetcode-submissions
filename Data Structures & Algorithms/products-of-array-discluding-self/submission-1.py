class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        result = [1] * len(nums)
        k = 1
        g = 1
        for i in range(len(nums)):
            result[i] = k
            k *= nums[i]
        
        for i in range(len(nums) - 1, -1, -1):
            result[i] *= g
            g *= nums[i]
        return result