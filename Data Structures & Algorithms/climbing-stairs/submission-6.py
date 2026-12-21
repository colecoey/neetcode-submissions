class Solution:
    def climbStairs(self, n: int) -> int:
        dp = [0, 1]
        i = 0
        while i <= n:
            dp[0], dp[1] = dp[1], dp[0] + dp[1]
            i += 1
        return dp[0]