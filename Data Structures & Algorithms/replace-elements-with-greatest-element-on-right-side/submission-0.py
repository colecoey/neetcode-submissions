class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        k, n = 0, len(arr)
        
        for i in range(n):
            if i == n - 1:
                arr[i] = -1
                break
            for j in range(i + 1, n):
                if arr[j] > k:
                    k = arr[j]
            arr[i] = k
            k = 0
        return arr 