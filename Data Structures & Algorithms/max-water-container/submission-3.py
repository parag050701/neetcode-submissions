class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l = 0
        r = len(heights) - 1
        area = 0
        final_area = 0
        while l != r:
            area = min(heights[l], heights[r]) * (r-l)
            final_area = max(final_area, area)
            if heights[l]<heights[r]:
                l += 1
            else:
                r -= 1
        return final_area