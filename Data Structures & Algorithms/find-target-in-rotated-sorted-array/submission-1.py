class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l = 0
        r = len(nums) - 1
        while l < r:
            mid = (l + r) // 2
            if nums[mid] > nums[r]:
                l = mid + 1 
            else:
                r = mid
        rotated_start = l

        if target >= nums[0] and rotated_start > 0:
            x = 0
            length = rotated_start - 1
        else:
            x = rotated_start
            length = len(nums) - 1

        while x < length:
            mid = (x + length) // 2
            if target > nums[mid]:
                x = mid + 1
            else:
                length = mid
        
        if nums[x] == target:
            return x
        else:
            return -1