from collections import defaultdict
import heapq
class Twitter:

    def __init__(self):
        self.tweet = defaultdict(list)
        self.following = defaultdict(set)
        self.time = 0
    def postTweet(self, userId: int, tweetId: int) -> None:
        self.time += 1
        self.tweet[userId].append([self.time, tweetId])

    def getNewsFeed(self, userId: int) -> List[int]:
        people = self.following[userId] | {userId}
        heap = []
        for person in people:
            if self.tweet[person]:
                index = len(self.tweet[person]) - 1
                time, tweetId = self.tweet[person][index]
                heap.append((-time, tweetId, person, index))
        heapq.heapify(heap)

        result = []
        while heap and len(result) < 10:
            negTime, tweetId, person, index = heapq.heappop(heap)
            result.append(tweetId)
            if index > 0:
                time, olderId = self.tweet[person][index - 1]
                heapq.heappush(heap, (-time, olderId, person, index - 1))
        return result
    def follow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].discard(followeeId)
