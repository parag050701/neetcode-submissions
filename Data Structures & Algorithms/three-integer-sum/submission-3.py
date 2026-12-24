class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)
        result = []
        for i in range(len(nums)):
            if i > 0 and nums[i] == nums[i -1]:
                continue
            left = i + 1
            right = len(nums) - 1
            while left<right:
                x = nums[i]
                if x == -(nums[left] + nums[right]) and left< right:
                    result.append([x, nums[left], nums[right]])
                    left += 1
                    while nums[left] == nums[left - 1] and left < right:
                        left += 1
                    right -= 1
                elif x < -(nums[left] + nums[right]):
                    left += 1
                else:
                    right -= 1
        return result