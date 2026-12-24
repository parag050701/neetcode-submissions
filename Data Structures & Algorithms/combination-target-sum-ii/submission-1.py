class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        path = []
        result = []
        candidates = sorted(candidates)
        def backtrack(i, total):
            if total == target:
                result.append(path.copy())
                return
            if total > target or i == len(candidates):
                return
            path.append(candidates[i])
            backtrack(i+1, total + candidates[i])
            path.pop()
            while i+1 < len(candidates) and candidates[i] == candidates[i+1]:
                i += 1
            backtrack(i+1, total)
        backtrack(0, 0)
        return result