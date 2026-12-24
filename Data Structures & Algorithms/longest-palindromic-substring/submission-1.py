class Solution:
    def longestPalindrome(self, s: str) -> str:
        best = 0
        start = 0
        for i in range(len(s)):
            left = i
            right = i + 1
            while left >= 0 and right < len(s) and s[left] == s[right]:
                if right - left + 1 > best:
                    best = right - left + 1
                    start = left
                left -= 1
                right += 1
            left = i
            right = i
            while left >= 0 and right < len(s) and s[left] == s[right]:
                if right - left + 1 > best:
                    best = right - left + 1
                    start = left
                left -= 1
                right += 1
        return s[start:start + best]