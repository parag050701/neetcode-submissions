class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        seen = {}
        l = 0
        r = 0
        maximum = 0
        longest = 0
        for r in range(len(s)):
            seen[s[r]] = seen.get(s[r], 0) + 1
            maximum = max(maximum, seen[s[r]])
            if k < (r-l+1)-maximum:
                seen[s[l]] = seen.get(s[l], 0) - 1 
                l += 1
                
            longest = max(longest, r-l+1)
        return longest