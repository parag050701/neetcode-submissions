import heapq
class MedianFinder:

    def __init__(self):
        self.small = []
        self.large = []

    def addNum(self, num: int) -> None:
        heapq.heappush(self.small,-num)
        number = -heapq.heappop(self.small)
        heapq.heappush(self.large, number)
        if len(self.small) < len(self.large):
            x = -heapq.heappop(self.large)
            heapq.heappush(self.small, x)
    def findMedian(self) -> float:
        if len(self.small) > len(self.large):
            return (-self.small[0])
        return (self.large[0] - self.small[0])/2
        