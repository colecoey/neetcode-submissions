class Solution:
    def countBits(self, n: int) -> List[int]:
        count = [0] * (n + 1)
        for i in range(n + 1):
            count[i] = bin(i).count('1')
        #     while i > 0:
        #         if i & 1 == 1:
        #             count[i] += 1
        #         i = i >> 1
        return count