class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        pivot = 0
        post = [0] * len(nums)
        pre = []
        total = 0
        if len(nums) == 1:
            return 0
        for i in range(len(nums)):
            total += nums[i]
            pre.append(total)
        total = 0
        for i in reversed(range(len(nums))):
            total += nums[i]
            post[i] = total

        for i in range(len(nums)):
            if i == 0 and post[i + 1] == 0:
                return i
            if i == len(nums) - 1 and pre[i - 1] == 0:                
                return i
            if i < len(nums) - 1:
                if pre[i - 1] == post[i + 1]:
                    return i
        
        return -1