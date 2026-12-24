class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        operators = {"+", "-", "/", "*"}
        stack = []
        for token in tokens:
            if stack and token in operators:
                x = stack.pop()
                y = stack.pop()
                if token == "+":
                    stack.append(int(y)+int(x))
                elif token == "-":
                    stack.append(int(y)-int(x))
                elif token == "/":
                    stack.append((int(y/x)))
                else:
                    stack.append(int(x)*int(y))
            else:
                stack.append(int(token))
        return stack[-1]