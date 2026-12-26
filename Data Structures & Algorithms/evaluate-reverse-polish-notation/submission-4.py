class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for t in tokens:
            if t == "+":
                op2 = stack.pop()
                op1 = stack.pop()
                stack.append(int(op1) + int(op2))
            elif t == "-":
                op2 = stack.pop()
                op1 = stack.pop()
                stack.append(int(op1) - int(op2))
            elif t == "/":
                op2 = stack.pop()
                op1 = stack.pop()
                stack.append(int(op1) / int(op2))
            elif t == "*":
                op2 = stack.pop()
                op1 = stack.pop()
                stack.append(int(op1) * int(op2))
            else:
                stack.append(t)

        return int(stack.pop())