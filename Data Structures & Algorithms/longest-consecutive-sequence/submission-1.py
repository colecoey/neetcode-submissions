class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set(nums)
        res = 0
        cur = 0
        for n in seen:
            if n - 1 not in seen:
                cur = 1
                while n + cur in seen:
                    cur += 1
                res = max(res, cur)
        return res