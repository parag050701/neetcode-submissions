import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        #speed, range over 1 to max(piles)
        l = 1
        r = max(piles)
        minimum_k = float('inf')
        while l <= r:
            k = math.ceil((l+r)/2)
            time = 0
            for pile in piles:
                time += math.ceil(pile/k)
            if time <= h:
                r = k - 1
                minimum_k = k
            else:
                l = k + 1
        return minimum_k