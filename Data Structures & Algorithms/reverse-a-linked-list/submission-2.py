# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(-1)
        dummy.next = head
        if head:
            while head.next:
                cur = head.next
                head.next = cur.next
                cur.next = dummy.next
                dummy.next = cur
            
        return dummy.next