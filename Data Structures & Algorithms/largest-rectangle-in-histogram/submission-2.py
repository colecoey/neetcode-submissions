class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        # width is index of cur num
        # so first example area of 2nd 7 is width of 3 if index starts at 1
        # then do 3 times min height of 1-3 which is 1 giving area of 1
        maxArea = 0
        stack = []

        for i, h in enumerate(heights):
            start = i
            while stack and stack[-1][1] > h:
                index, height = stack.pop()
                maxArea = max(maxArea, height * (i - index))
                start = index
            stack.append((start, h))
        
        for i, h in stack:
            maxArea = max(maxArea, h * (len(heights) - i))

        return maxArea