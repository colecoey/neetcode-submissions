class Solution:
    def trap(self, height: List[int]) -> int:
        tallest = max(height)
        stop = height.index(tallest)
        water, l, r = 0, len(height) - 1, len(height) - 1
        temp = 0
        while r >= stop:
            if height[r] >= height[l]:
                l = r
                water += temp
                temp = 0
            temp += height[l] - height[r]
            r -= 1
        l, r, temp = 0, 0, 0
        while r <= stop:
            if height[r] >= height[l]:
                l = r
                water += temp
                temp = 0
            temp += height[l] - height[r]
            r += 1
        return water

