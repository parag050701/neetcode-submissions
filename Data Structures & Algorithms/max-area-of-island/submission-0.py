class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        row = len(grid)
        col = len(grid[0])
        max_area = 0
        visited = set()
        def dfs(r,c):
            if (r<0 or r>= row or c < 0 or c >= col or (r,c) in visited or grid[r][c]!= 1):
                return 0
            visited.add((r,c))
            bottom = dfs(r + 1, c)
            top = dfs(r - 1, c)
            right = dfs(r, c + 1)
            left = dfs(r, c - 1)
            return 1 + right + left + top + bottom
        for r in range(row):
            for c in range(col):
                if (r,c) not in visited and grid[r][c] == 1:
                    area = dfs(r,c)
                    max_area = max(area, max_area)
        return max_area