class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        
        operator = {"+" , "-" , "*", "/"}
        stack = []
        for token in tokens:
            if token in operator:
                x = stack.pop()
                y = stack.pop()
                if token == "+":
                    stack.append(int(y) + int(x))
                elif token == "-":
                    stack.append(int(y) - int(x))
                elif token == "*":
                    stack.append(int(y) * int(x))
                else:
                    stack.append((int(y/x)))
            else:
                stack.append(int(token))
        return stack.pop()