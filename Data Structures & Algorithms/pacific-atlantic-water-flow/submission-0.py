class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        atl = set()
        pac = set()
        rows = len(heights)
        cols = len(heights[0])
        prev = float('-inf')
        def dfs(r, c, check, prev):
            if (r < 0 or r >= rows or c < 0 or c >= cols or (r,c) in check or heights[r][c] < prev):
                return
            check.add((r,c))
            h = heights[r][c] 
            dfs(r + 1, c, check, h)
            dfs(r - 1, c, check, h)
            dfs(r, c + 1, check, h)
            dfs(r, c - 1, check, h)
        
        for c in range(cols):
            dfs(0, c, pac, prev)
            dfs(rows-1, c, atl, prev)
        for r in range(rows):
            dfs(r, 0, pac, prev)
            dfs(r, cols-1, atl, prev)
        result = []
        for r in range(rows):
            for c in range(cols):
                if (r,c) in pac and (r,c) in atl:    
                    result.append([r,c])
        return result