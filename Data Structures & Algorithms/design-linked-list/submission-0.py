class LinkedNode:
    
    def __init__(self, val, next_node=None, prev_node=None):
        self.val = val
        self.next = next_node
        self.prev = prev_node

class MyLinkedList:

    def __init__(self):
        self.head = LinkedNode(-1)
        self.tail = self.head

    def get(self, index: int) -> int:
        i = 0
        curr = self.head.next

        while curr:
            if i == index:
                return curr.val
            i += 1
            curr = curr.next

        return -1

    def addAtHead(self, val: int) -> None:
        new = LinkedNode(val)
        if self.head.next:
            self.head.next.prev = new
            new.next = self.head.next
            new.prev = self.head
            self.head.next = new
        else:
            self.head.next = new
            new.prev = self.head
            self.tail = new

    def addAtTail(self, val: int) -> None:
        new = LinkedNode(val)
        self.tail.next = new
        new.prev = self.tail
        self.tail = new

    def addAtIndex(self, index: int, val: int) -> None:
        i = 0
        curr = self.head
        new = LinkedNode(val)

        while i < index and curr:
            i += 1
            curr = curr.next

        if curr and curr == self.tail:
            self.addAtTail(val)
        elif curr:
            curr.next.prev = new
            new.prev = curr
            new.next = curr.next
            curr.next = new


    def deleteAtIndex(self, index: int) -> None:
        i = 0
        curr = self.head.next

        while i < index and curr:
            i += 1
            curr = curr.next

        if curr and curr == self.tail:
            self.tail = self.tail.prev
            self.tail.next = None
        elif curr:
            curr.prev.next = curr.next
            curr.next.prev = curr.prev

# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)