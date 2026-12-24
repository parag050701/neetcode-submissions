class Solution:
    def partition(self, s: str) -> List[List[str]]:
        path = []
        result = []
        
        
        def palindrome(piece):
            l = 0
            r = len(piece) - 1
            while l < r:
                if piece[l] == piece[r]:
                    l += 1
                    r -= 1
                else:
                    return False
            return True
        
        def backtrack(i):
            if i == len(s):
                result.append(path.copy())
                return
            for j in range(i, len(s)):
                piece = s[i:j+1]
                x = palindrome(piece)
                if x:
                    path.append(piece)
                    backtrack(j+1)
                    path.pop()
        backtrack(0)
        return result