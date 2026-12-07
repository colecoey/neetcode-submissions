class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack = []

        for op in operations:
            if op == "C":
                stack.pop()
            elif op == "D":
                ds = stack[-1] * 2
                stack.append(ds)
            elif op == "+":
                s2 = stack[-1]
                s1 = stack[-2]
                stack.append(s1 + s2)
            else:
                stack.append(int(op))
        
        return sum(stack)





