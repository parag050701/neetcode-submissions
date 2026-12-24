class Solution:
    def minWindow(self, s: str, t: str) -> str:
        t1 = {}
        for char in t:
            t1[char] = t1.get(char, 0) + 1
        need_count = len(t1)

        s1 = {}
        count = 0
        l = 0
        shortest = float('inf')

        for r in range(len(s)):
            s1[s[r]] = s1.get(s[r], 0) + 1
            if s[r] in t1 and s1[s[r]] == t1[s[r]]:
                count += 1                      

            while count == need_count:
                if r - l + 1 < shortest:
                    shortest = r - l + 1
                    start = l
                    end = r
                s1[s[l]] -= 1
                if s[l] in t1 and s1[s[l]] < t1[s[l]]:
                    count -= 1                 
                l += 1

        if shortest == float('inf'):
            return ""
        return s[start:end + 1]