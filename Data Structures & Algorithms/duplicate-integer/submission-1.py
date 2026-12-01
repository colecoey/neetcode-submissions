class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        length = len(nums)
        seen = set()


        for i in range(length):
            num = nums[i]
            if num in seen:
                return True

            seen.add(num)
            
        return False