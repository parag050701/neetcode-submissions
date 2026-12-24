class Solution:
    def longestPalindrome(self, s: str) -> str:
        long = str()
        for i in range(len(s)):
            left = i
            right = i+1
            while left >= 0 and right < len(s) and s[left] == s[right]:
                long = s[left:right+1] if len(long) < len(s[left:right+1]) else long
                left -= 1
                right += 1
            left = i
            right = i
            while left >= 0 and right < len(s) and s[left] == s[right]:
                long = s[left:right+1] if len(long) < len(s[left:right+1]) else long
                left -= 1
                right += 1
        return long