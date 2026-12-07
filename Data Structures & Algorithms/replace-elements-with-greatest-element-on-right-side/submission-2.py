class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        left = 0
        
        for n in arr:
            right = len(arr) - 1
            largest = 0
            while left < right:
                if arr[right] > largest:
                    largest = arr[right]
                right -= 1
            arr[left] = largest
            left += 1

        arr[-1] = -1
        return arr

