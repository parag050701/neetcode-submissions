class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        d1_dict = {}
        for char in s1:
            d1_dict[char] = d1_dict.get(char, 0) + 1
        
        d2_dict = {}
        l = 0
        for r in range(len(s2)):
            d2_dict[s2[r]] = d2_dict.get(s2[r], 0) + 1
            if (r - l + 1) == len(s1):
                if d2_dict == d1_dict:
                    return True
                d2_dict[s2[l]] = d2_dict.get(s2[l], 0) - 1
                if d2_dict[s2[l]] < 1:
                    del [d2_dict[s2[l]]]
                l += 1
        return False