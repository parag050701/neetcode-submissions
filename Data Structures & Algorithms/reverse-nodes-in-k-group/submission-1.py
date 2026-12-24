# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy = ListNode(0,head)
        tail = dummy
        groupPrev = dummy
        n = 0
        while True:
            tail = groupPrev
            for i in range(k):
                if tail.next is None:
                    return dummy.next
                tail = tail.next

            groupNext = tail.next
            prev = groupNext
            curr = groupPrev.next

            while curr != groupNext:
                tmp = curr.next
                curr.next = prev
                prev = curr
                curr = tmp
            groupfirst = groupPrev.next
            groupPrev.next = tail
            groupPrev = groupfirst