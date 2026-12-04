class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        max_count = 0
        count = 0
        for num in nums:
            if num == 1:
                count += 1
            if count > max_count:
                max_count = count
                
            elif num == 0:
                if count > max_count:
                    max_count = count
                count = 0
        return max_count
            