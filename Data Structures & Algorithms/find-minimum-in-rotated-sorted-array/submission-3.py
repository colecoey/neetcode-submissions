class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums) - 1
        if len(nums) == 1:
            return nums[0]
        while l < r:
            m = (l + r) // 2
            if r - l == 1:
                return min(nums[l], nums[r])
            if nums[m] > nums[l] and nums[m] > nums[r]:
                if nums[l] > nums[r]:
                    l = m
                else:
                    r = m 
            elif nums[m] < nums[l] and nums[m] < nums[r]:
                if nums[l] < nums[r]:
                    l = m
                else:
                    r = m
            else:
                if nums[l] > nums[r]:
                    l = m
                else:
                    r = m