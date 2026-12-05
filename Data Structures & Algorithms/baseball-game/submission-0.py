class Solution:
    def calPoints(self, operations: List[str]) -> int:
        total, stack = 0, []
        
        for op in operations:
            if op == '+':
                prev1 = stack.pop()
                prev2 = stack.pop()
                stack.append(prev2)
                stack.append(prev1)
                stack.append(prev1 + prev2)
            elif op == 'D':
                prev = stack.pop()
                stack.append(prev)
                stack.append(2 * prev)
            elif op == 'C':
                stack.pop()
            else:
                stack.append(int(op))
            
        while stack:
            curr = stack.pop()
            total += curr
        return total