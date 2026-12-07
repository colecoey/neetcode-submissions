class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        largest = 0
        for i in range(len(arr) - 1, -1, -1):
            cur = arr[i]
            arr[i] = largest
            if cur > largest:
                largest = cur
        arr[-1] = -1
        return arr

