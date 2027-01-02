class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        target = k*threshold
        windowSum = sum(arr[:k])
        count = 1 if windowSum>=target else 0

        for i in range(k,len(arr)):
            windowSum+=arr[i]-arr[i-k]
            if windowSum>=target:
                count+=1
        return count