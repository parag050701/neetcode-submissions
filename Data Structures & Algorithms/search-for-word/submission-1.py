class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        rows = len(board)
        cols = len(board[0])
        visited = set()
        def backtrack(r,c, k):
            if k == len(word):
                result = True
                return True
            if r < 0 or r >= rows or c < 0 or c >= cols or board[r][c] != word[k] or (r,c) in visited:
                return
            visited.add((r,c))
            k += 1
            top = backtrack(r+1, c, k)
            bottom = backtrack(r-1, c, k)
            right =backtrack(r, c+1, k)
            left = backtrack(r, c-1, k)
            found = top or bottom or right or left
            visited.remove((r,c))
            return found
        for r in range(rows):
            for c in range(cols):
                x = backtrack(r,c,0)
                if x == True:
                    return True
        return False
        