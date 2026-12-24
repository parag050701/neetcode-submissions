class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        compare = {}
        for char in s1:
            if char not in compare:
                compare[char] = 0
            compare[char] += 1
        compare1 = {}
        l = 0
        for r in range(len(s2)):
            if s2[r] not in compare1:
                compare1[s2[r]] = 0
            compare1[s2[r]] += 1
            if len(s1) == (r-l+1):
                if compare == compare1:
                    return True
                compare1[s2[l]] -= 1
                if compare1[s2[l]] < 1:
                    del [compare1[s2[l]]]
                l += 1
        return False 