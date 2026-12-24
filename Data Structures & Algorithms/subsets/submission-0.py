class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        result = []
        path = []
        def build(i):
            if  i == len(nums):
                result.append(path.copy())
                return
            path.append(nums[i])
            build(i+1)
            path.pop()
            build(i+1)
        build(0)
        return result
