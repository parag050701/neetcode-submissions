class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        ends = []
        for num in nums:
            if not ends or ends[-1] < num:
                ends.append(num)
            else:
                left,right = 0, len(ends)-1
                while left <= right:
                    mid = (left + right)//2
                    if ends[mid] >= num:
                        result = mid
                        right = mid - 1
                    else:
                        left = mid + 1
                ends[left] = num
        return len(ends)