class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        d = {}
        l = 0
        longest = 0
        maxf = 0 
        for r in range(len(s)):
            d[s[r]] = d.get(s[r], 0) + 1
            maxf = max(d[s[r]], maxf)
            if (r - l + 1) - maxf > k:
                d[s[l]] = d.get(s[l], 0) - 1
                l += 1
            longest = max(longest, r - l + 1)
        return longest
            