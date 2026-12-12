class Solution:
    def isValid(self, s: str) -> bool:
        close = {")": "(", "]": "[", "}": "{"}
        stack = []

        for c in s:
            if c in close and stack:
                if close.get(c) != stack[-1]:
                    return False
                else:
                    stack.pop()
            else:
                stack.append(c)
        return len(stack) == 0
