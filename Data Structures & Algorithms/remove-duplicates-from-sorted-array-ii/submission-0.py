class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        l, r = 2, 2
        if len(nums) == 2 or len(nums) == 1:
            return len(nums)

        while r < len(nums):
            if nums[l - 2] != nums[r]:
                nums[l] = nums[r]
                l += 1
            r += 1
        return l
