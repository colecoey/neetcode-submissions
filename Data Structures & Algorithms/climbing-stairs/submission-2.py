class Solution:
    def climbStairs(self, n: int) -> int:
        one = 0
        two = 1

        for _ in range(n):
            temp = two
            two = one + two
            one = temp
            #one, two = two, one + two
        return two