class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        result = []
        path = []
        seen = set()
        def dfs():
            if len(path) == len(nums):
                result.append(path.copy())
                return
            for j in range(len(nums)):
                if nums[j] in seen:
                    continue  
                seen.add(nums[j])
                path.append(nums[j])
                dfs()         
                path.pop()
                seen.remove(nums[j])
        dfs()
        return result