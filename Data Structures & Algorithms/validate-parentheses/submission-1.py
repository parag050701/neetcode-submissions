# either the char is an opener or closer, so if else this condition, popping will have its own condition of checking if stack is empty, or if the char is not present on top of stack. 
class Solution:
    def isValid(self, s: str) -> bool:
        d = {}
        d[")"] = "("
        d["}"] = "{"
        d["]"] = "["
        stack = []
        for char in s:
            if char in d:
                if len(stack) == 0 or stack[-1] != d[char]:
                    return False
                stack.pop(-1)
            else:
                stack.append(char)
        return len(stack) == 0
            