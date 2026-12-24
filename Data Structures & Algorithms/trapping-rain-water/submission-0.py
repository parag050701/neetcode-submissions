class Solution:
    def trap(self, height: List[int]) -> int:
        left = [0] * len(height)
        right = [0] * len(height)
        left_max = 0
        right_max = 0
        trapped_area = 0
        for i in range(len(height)):
            left_max = max(height[i], left_max)
            left[i] = left_max
        for i in range(len(height) -1, -1, -1 ):
            right_max = max(height[i], right_max)
            right[i] = right_max
        for i in range(len(height)):
            area = min(left[i], right[i]) - height[i]
            if area < 0:
                area = 0
            trapped_area += area
        return trapped_area