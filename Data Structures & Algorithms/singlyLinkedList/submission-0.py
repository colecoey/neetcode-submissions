class ListNode:
    def __init__(self, val, next_node=None):
        self.val = val
        self.next = next_node

class LinkedList:
    
    def __init__(self):
        self.head = ListNode(-1)
        self.tail = self.head

    def get(self, index: int) -> int:
        count = 0
        curr = self.head.next
        while curr:
            if count == index:
                return curr.val
            count += 1
            curr = curr.next
        return -1

    def insertHead(self, val: int) -> None:
        new = ListNode(val)
        if self.head.next:
            realHead = self.head.next
            self.head.next = new
            new.next = realHead
        else:
            self.head.next = new
            self.tail = new

    def insertTail(self, val: int) -> None:
        new = ListNode(val)
        if self.tail:
            self.tail.next = new
            self.tail = new
        else:
            self.tail = new

    def remove(self, index: int) -> bool:
        count = 0
        curr = self.head
        while count < index and curr:    
            count += 1
            curr = curr.next

        if curr and curr.next:
            if curr.next == self.tail:
                self.tail = curr
            curr.next = curr.next.next
            return True
        return False

    def getValues(self) -> List[int]:
        curr = self.head.next
        values = []
        while curr:
            values.append(curr.val)
            curr = curr.next
        return values

