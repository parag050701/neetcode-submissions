class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        path = []
        result = []
        nums = sorted(nums)
        def backtrack(i):
            if i == len(nums):
                result.append(path.copy())
                return
            path.append(nums[i])
            backtrack(i+1)
            path.pop()
            while len(nums) > i+1 and nums[i] == nums[i+1]:
                i += 1
            backtrack(i+1)
        backtrack(0)
        return result