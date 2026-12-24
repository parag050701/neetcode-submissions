class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left = 0
        right = len(heights) - 1
        max_area = 0
        for i in range(len(heights)):
            while left < right:
                h = min(heights[left], heights[right])
                dist = right - left
                max_area = max(max_area, dist*h)
                if heights[left] < heights[right] and left < right:
                    left += 1
                else:
                    right -= 1
        return max_area