import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l = 1
        r = max(piles)
        best_speed = float('inf')
        while l <= r:
            mid = math.ceil((l + r)/2)
            hours = 0
            for pile in piles:
                hours += math.ceil(pile/mid)
            
            if hours <= h:
                r = mid - 1
                best_speed = min(best_speed, mid)
            elif hours > h:
                l = mid + 1
                
        return best_speed
