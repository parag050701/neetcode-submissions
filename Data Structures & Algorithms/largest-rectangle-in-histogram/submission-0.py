class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        max_area = 0
        stack = []
        for i in range(len(heights)):
            start = i
            while stack and stack[-1][1]>heights[i]:
                s, top_h = stack.pop()
                max_area = max(max_area, (i-s)*top_h)
                start = s
            stack.append((start, heights[i]))
        
        for s, h in stack:
            max_area = max(max_area, h*(len(heights)-s))
        return max_area