import heapq
from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = Counter(nums)
        heap = []
        for x,y in count.items():
            heapq.heappush(heap, (y,x))
            if len(heap) > k:
                heapq.heappop(heap)
        return [key for value,key in heap]