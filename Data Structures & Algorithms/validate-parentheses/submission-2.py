class Solution:
    def isValid(self, s: str) -> bool:
        brackets = {")":"(", "]":"[", "}":"{"}
        stack = []
        for char in s:
            if char in brackets:
                if len(stack) == 0 or stack[-1] != brackets[char]:
                    return False
                stack.pop(-1)
            else:
                stack.append(char)
        return len(stack) == 0