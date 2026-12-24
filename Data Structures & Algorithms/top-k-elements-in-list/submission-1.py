import heapq

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d = {}
        for num in nums:
            d[num] = d.get(num , 0 ) + 1
        
        h = []
        for num, count in d.items():
            heapq.heappush(h, (count, num))
            if len(h) > k:
                heapq.heappop(h)
        
        result = []
        for count, num in h:
            result.append(num)
        return result