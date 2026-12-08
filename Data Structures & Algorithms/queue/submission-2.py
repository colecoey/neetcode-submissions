class LinkedNode:
    def __init__(self, val, prev=None, next=None):
        self.val = val
        self.prev = prev
        self.next = next

class Deque:
    
    def __init__(self):
        self.head = LinkedNode(-1)
        self.tail = LinkedNode(-1)
        self.head.next = self.tail
        self.tail.prev = self.head
        self.length = 0

    def isEmpty(self) -> bool:
        return self.length == 0

    def append(self, value: int) -> None:
        new = LinkedNode(value)
        prev = self.tail.prev
 
        new.prev = prev
        new.next = self.tail
        prev.next = new
        self.tail.prev = new
        
        self.length += 1

    def appendleft(self, value: int) -> None:
        new = LinkedNode(value)
        cur = self.head.next
        
        
        new.prev = self.head
        new.next = cur
        cur.prev = new
        self.head.next = new

        self.length += 1

    def pop(self) -> int:
        if self.isEmpty():
            return -1

        cur = self.tail.prev
        cur.prev.next = self.tail
        self.tail.prev = cur.prev

        self.length -= 1
        return cur.val

    def popleft(self) -> int:
        if self.isEmpty():
            return -1

        cur = self.head.next
        nxt = cur.next
        prev = cur.prev

        prev.next = nxt
        nxt.prev = prev

        self.length -= 1
        return cur.val
