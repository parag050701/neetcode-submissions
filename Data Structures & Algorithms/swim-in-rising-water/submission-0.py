import heapq
class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        heap = [(grid[0][0], 0, 0)]
        visited = set()
        while heap:
            time, r, c = heapq.heappop(heap)
            if r == (len(grid) -1) and c == (len(grid[0]) -1):
                return time
            if (r,c) in visited:
                continue
            visited.add((r, c))
            for dr, dc in [(-1,0), (1,0), (0,-1), (0,1)]:
                nr = dr + r
                nc = dc + c
                if 0 <= nr and nr < len(grid) and 0 <= nc and nc < len(grid[0]):
                    h = grid[nr][nc]
                    heapq.heappush(heap, (max(h,time), nr, nc))