import heapq
class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        visited = set()
        heap = [(0, 0)]
        total = 0
        while heap:
            cost,i= heapq.heappop(heap)
            x,y = points[i]
            if i in visited:
                continue
            visited.add(i)
            total += cost
            for j in range(len(points)):
                if j in visited:
                    continue
                px, py = points[j]
                dist = abs(x-px) + abs(y-py)
                heapq.heappush(heap, (dist, j))
        return total