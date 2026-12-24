# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode(0,head)
        tail = dummy
        fast = head
        for i in range(n):
            fast = fast.next
        while fast:
            fast = fast.next
            tail = tail.next
        tail.next = tail.next.next

        return dummy.next