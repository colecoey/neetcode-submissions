class Solution:

    def encode(self, strs: List[str]) -> str:
        string = ""
        for s in strs:
            string += str(len(s)) + "#" + s
        return string
    def decode(self, s: str) -> List[str]:
        res = []
        i = 0
        print(s)
        while i < len(s) - 1:
            string = ""
            length = ""
            while i + 1 < len(s) and s[i] != "#":
                length += s[i]
                i += 1

            j = i + 1
            length = int(length)
            while length > 0:
                string += s[j]
                j += 1
                length -= 1
            i = j
            res.append(string)
        return res