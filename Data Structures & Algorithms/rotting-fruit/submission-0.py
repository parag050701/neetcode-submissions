class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        count = 0
        time = 0
        queue = deque()
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    count += 1
                if grid[r][c] == 2:
                    queue.append((r,c))
        while queue and count > 0:
            time += 1
            for i in range(len(queue)):
                r, c = queue.popleft()
                for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                    nr = r + dr
                    nc = c + dc
                    if 0<=nr<rows and 0<=nc<cols and grid[nr][nc] == 1:
                        count -= 1
                        grid[nr][nc] = 2
                        queue.append((nr, nc))
        if count == 0:
            return time
        return -1