class Solution:
    def search(self, nums: List[int], target: int) -> int:

# 2 cases: left half sorted, right half sorted. 
# put checks for both with nums[mid] deciding which half to dig into deeper
        l = 0
        r = len(nums) - 1

        while l <= r:
            mid = (l + r)//2
            if nums[l] <= nums[mid]:
                if nums[l] <= target <= nums[mid]:
                    r = mid - 1
                else:
                    l = mid + 1
            elif nums[mid] <= nums[r]:
                if nums[mid] <= target <= nums[r]:
                    l = mid + 1
                else:
                    r = mid - 1
            if target == nums[mid]:
                return mid 
        return -1