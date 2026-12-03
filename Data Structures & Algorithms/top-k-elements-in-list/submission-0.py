class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res = {}
        ans = []
        for num in nums:
            res[num] = 1 + res.get(num, 0)

        for i in range(k):
            largest = 0
            frequent = 0
            for key, value in res.items():
                if value > largest and key not in ans:
                    largest = value
                    frequent = key
        
            ans.append(frequent)
        return ans
