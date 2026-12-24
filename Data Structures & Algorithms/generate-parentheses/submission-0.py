class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        path = []
        result = []
        opens = 0
        close = 0
        def backtrack(opens, close):
            if len(path) == 2*n:
                result.append(("".join(path)))
                return
            if opens < n:
                path.append("(")
                backtrack(opens + 1, close)
                path.pop()
                
            if close < opens:
                path.append(")")
                backtrack(opens,close + 1)
                path.pop()
        backtrack(0,0)
        return result