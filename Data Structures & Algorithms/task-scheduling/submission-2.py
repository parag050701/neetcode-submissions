import heapq
from collections import deque, Counter
class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        count = Counter(tasks)
        heap = [-c for c in count.values()]
        heapq.heapify(heap)
        queue = deque()
        time = 0
        while heap or queue:
            time += 1
            if heap:
                char = heapq.heappop(heap) + 1
                if char != 0:
                    queue.append([char, time + n])
            if queue and queue[0][1] == time:
                x = queue.popleft()
                heapq.heappush(heap, x[0])
        return time