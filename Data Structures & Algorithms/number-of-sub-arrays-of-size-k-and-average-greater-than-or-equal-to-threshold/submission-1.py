class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        l = 0
        sub, res = 0, 0
        for r in range(len(arr)):
            sub += arr[r]
            if r - l + 1 == k:
                if sub / k >= threshold: res += 1
                sub -= arr[l]
                l += 1
        return res