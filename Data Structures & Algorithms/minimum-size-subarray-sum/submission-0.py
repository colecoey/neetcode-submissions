class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        l, sub = 0, 0
        length = float("inf")
        
        for r in range(len(nums)):
            sub += nums[r]
            while sub >= target:
                length = min(length, r - l + 1)
                sub -= nums[l]
                l += 1
                
        return 0 if length == float("inf") else length