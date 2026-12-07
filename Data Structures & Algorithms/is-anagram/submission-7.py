class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        res = {}
        countS = [0] * 26
        countT = [0] * 26
        for i in range(len(s)):
            countS[ord(s[i]) - ord("a")] += 1
            countT[ord(t[i]) - ord("a")] += 1
        res[s] = tuple(countS)
        res[t] = tuple(countT)

        return res[s] == res[t]