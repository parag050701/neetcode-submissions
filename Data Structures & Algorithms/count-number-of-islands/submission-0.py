class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        visited = set()
        rows = len(grid)
        col = len(grid[0])
        count = 0
        def dfs(r,c):
            if (r<0 or r>= rows or c<0 or c>=col or grid[r][c]!= "1" or (r,c) in visited):
                return
            visited.add((r,c))
            dfs(r+1, c)
            dfs(r-1, c)
            dfs(r, c+1)
            dfs(r, c-1)
        for r in range(rows):
            for c in range(col):
                if grid[r][c] == "1" and (r, c) not in visited:
                    count += 1          
                    dfs(r, c)      
        return count