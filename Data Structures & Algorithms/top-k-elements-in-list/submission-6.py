from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = Counter(nums)
        bucket = [[] for i in range(len(nums)+1)]
        for key, value in count.items():
            bucket[value].append(key)
        return [num for group in reversed(bucket) for num in group][:k]