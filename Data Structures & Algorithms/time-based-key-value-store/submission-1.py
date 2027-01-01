class TimeMap:

    def __init__(self):
        self.emotion = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key in self.emotion:
            self.emotion[key].append([timestamp, value])
        else:
            self.emotion[key] = [[timestamp, value]]

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.emotion:
            return ""
        l, r = 0, len(self.emotion[key]) - 1

        while l <= r:
            m = (l + r) // 2
            if self.emotion[key][m][0] == timestamp:
                return self.emotion[key][m][1]
            elif self.emotion[key][m][0] < timestamp:
                l = m + 1
            else:
                r = m - 1
        return self.emotion[key][r][1] if r >= 0 else ""
