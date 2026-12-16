class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        letters = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz"
        }
        res = []

        if not digits:
            return res
        def backtrack(i, cur):
            if len(cur) == len(digits):
                res.append(cur)
                return
            for char in letters[digits[i]]:
                backtrack(i + 1, cur + char)

        backtrack(0, "")
        return res