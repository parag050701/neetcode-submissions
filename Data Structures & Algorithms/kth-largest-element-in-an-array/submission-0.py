import heapq
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        heap = []
        for num in nums:
            heap.append(-num)
        heapq.heapify(heap)
        for i in range(k):
            result =  - heapq.heappop(heap)
        return result