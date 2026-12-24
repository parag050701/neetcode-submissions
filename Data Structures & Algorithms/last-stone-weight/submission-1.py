import heapq
class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        neg_stones = []
        for stone in stones:
            neg_stones.append(-stone)
        heapq.heapify(neg_stones)

        while len(neg_stones) >= 2:
            x = -(heapq.heappop(neg_stones))
            y = -(heapq.heappop(neg_stones))
            if x < y:
                heapq.heappush(neg_stones, -(y - x))
            elif x > y:
                heapq.heappush(neg_stones, -(x - y))
            else:
                continue
        if len(neg_stones) > 0:
            return -neg_stones[0] 
        return 0