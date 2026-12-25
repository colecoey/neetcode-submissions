class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        total = 0
        res = 0
        prefixMap = {0: 1}
        for n in nums:
            total += n
            dif = total - k
            res += prefixMap.get(dif, 0)
            prefixMap[total] = 1 + prefixMap.get(total, 0)  
        return res