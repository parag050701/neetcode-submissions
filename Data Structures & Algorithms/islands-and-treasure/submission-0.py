from collections import deque
class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        rows = len(grid)
        cols = len(grid[0])
        queue = deque()
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 0:
                    queue.append((r,c))
        dist = 0
        while queue:
            dist += 1
            for i in range(len(queue)): 
                r,c = queue.popleft()
                for dr, dc in [(1,0), (-1, 0), (0, 1), (0, -1)]:
                    nr = dr + r
                    nc = dc + c
                    if (0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 2147483647):
                        grid[nr][nc] = dist            
                        queue.append((nr, nc))