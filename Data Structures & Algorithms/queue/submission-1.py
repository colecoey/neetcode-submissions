class LinkedNode:
    def __init__(self, val, prev=None, next=None):
        self.val = val
        self.prev = prev
        self.next = next

class Deque:
    
    def __init__(self):
        self.head = LinkedNode(-1)
        self.tail = LinkedNode(-1)
        self.length = 0

    def isEmpty(self) -> bool:
        if self.length == 0:
            return True
        return False

    def append(self, value: int) -> None:
        new = LinkedNode(value)
        if self.length == 0:
            self.head.next = new
            self.tail.prev = new
        self.tail.prev.next = new
        new.prev = self.tail.prev
        new.next = self.tail
        self.tail.prev = new
        self.length += 1

    def appendleft(self, value: int) -> None:
        new = LinkedNode(value)
        if self.length == 0:
            self.head.next = new
            self.tail.prev = new
        cur = self.head.next
        new.prev = self.head
        new.next = cur
        cur.prev = new
        self.head.next = new
        self.length += 1

    def pop(self) -> int:
        if self.length == 0:
            return -1
        cur = self.tail.prev
        self.tail.prev.prev.next = self.tail
        self.tail.prev = self.tail.prev.prev
        self.length -= 1

        return cur.val

    def popleft(self) -> int:
        if self.length == 0:
            return -1
        cur = self.head.next
        self.head.next = self.head.next.next
        self.head.next.prev = self.head
        self.length -= 1

        return cur.val
