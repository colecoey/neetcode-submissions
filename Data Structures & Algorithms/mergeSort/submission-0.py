# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def mergeSort(self, pairs: List[Pair]) -> List[Pair]:
        s = 0
        e = len(pairs) - 1

        def merge(s, m, e, pairs):
            left = pairs[s:m + 1]
            right = pairs[m + 1:e + 1]
            arr = []
            l, r = 0, 0

            while l < len(left) and r < len(right):
                if left[l].key <= right[r].key:
                    arr.append(left[l])
                    l += 1
                else:
                    arr.append(right[r])
                    r += 1
            arr.extend(left[l:])
            arr.extend(right[r:])
            pairs[s:e + 1] = arr

        def sort(s, e, pairs):
            if e - s + 1 <= 1:
                return pairs
            m = (s + e) // 2

            sort(s, m, pairs)
            sort(m + 1, e, pairs)

            merge(s, m, e, pairs)

            return pairs
        
        return sort(s, e, pairs)

        