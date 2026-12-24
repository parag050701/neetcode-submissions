class Solution:
    def partition(self, s: str) -> List[List[str]]:
        path = []
        result = []

        def palindrome(piece):
            if piece == piece[::-1]:
                return True
            return False
        
        def backtrack(i):
            if i == len(s):
                result.append(path.copy())
                return
            for j in range(i, len(s), 1):
                piece = s[i:j+1]
                if palindrome(piece):
                    path.append(piece) 
                    backtrack(j+1)
                    path.pop()
        backtrack(0)
        return result