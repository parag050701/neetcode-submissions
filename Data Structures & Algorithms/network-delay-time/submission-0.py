import heapq
class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        visited = set()
        graph = defaultdict(list)
        heap = [(0,k)]
        for u,v,t in times:
            graph[u].append((v,t))
        time = 0
        ans = 0
        while heap:
            time, comp = heapq.heappop(heap)
            if comp in visited:
                continue
            visited.add(comp)
            ans = time
            for nh, t in graph[comp]:
                heapq.heappush(heap, (time + t, nh))
        if len(visited) == n:
            return ans
        return -1