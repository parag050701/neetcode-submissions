class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        unique = set()
        l = 0
        r = 0
        longest = 0
        while r in range(len(s)):
            while s[r] in unique:
                unique.remove(s[l])
                l += 1
            unique.add(s[r])
            i = r - l + 1
            longest = max(i, longest)
            r += 1
        return longest