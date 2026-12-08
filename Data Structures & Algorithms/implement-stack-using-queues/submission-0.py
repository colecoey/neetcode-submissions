class MyStack:

    def __init__(self):
        self.q1 = deque()
        self.q2 = deque()

    def push(self, x: int) -> None:
        if self.q1:
            self.q2.append(x)
            while self.q1:
                self.q2.append(self.q1.popleft())
        else:
            self.q1.append(x)
            while self.q2:
                self.q1.append(self.q2.popleft())
    def pop(self) -> int:
        if self.q1:
            return self.q1.popleft()
        elif self.q2:
            return self.q2.popleft()

    def top(self) -> int:
        if self.q1:
            return self.q1[0]
        elif self.q2:
            return self.q2[0]


    def empty(self) -> bool:
        return len(self.q1) == 0 and len(self.q2) == 0


# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()