# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def quickSort(self, pairs: List[Pair]) -> List[Pair]:
        s = 0
        e = len(pairs) - 1
        def helper(s, e):
            if e - s + 1 <= 1:
                return pairs

            pivot = pairs[e].key
            left = s

            for i in range(s, e):
                if pairs[i].key < pivot:
                     pairs[left], pairs[i] = pairs[i], pairs[left]
                     left += 1

            pairs[e], pairs[left] = pairs[left], pairs[e]
            helper(s, left - 1)
            helper(left + 1, e)
        helper(s, e)
        return pairs
