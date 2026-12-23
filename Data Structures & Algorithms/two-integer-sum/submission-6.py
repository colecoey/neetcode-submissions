class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}

        for i in range(len(nums)):
            dif = target - nums[i]
            if dif in seen:
                match = seen.get(dif)
                return[match, i]
            seen[nums[i]] = i