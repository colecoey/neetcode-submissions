class Solution:
    def trap(self, height: List[int]) -> int:
        maxLeft = []
        m = 0
        for h in height:
            maxLeft.append(m)
            if h > m:
                m = h
        m = 0
        maxRight = [0] * (len(height))
        for i in range(len(height) - 1, -1, -1):
            maxRight[i] = m
            if height[i] > m:
                m = height[i]
        water = 0
        for i in range(len(height)):
            trap = min(maxLeft[i], maxRight[i]) - height[i]
            if trap > 0:
                water += trap
        return water
