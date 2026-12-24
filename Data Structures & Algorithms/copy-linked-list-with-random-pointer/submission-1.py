"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        
        curr = head
        cache = {None:None}
        while curr:
            cache[curr] = Node(curr.val)
            curr = curr.next
        curr = head
        while curr:
            copy = cache[curr]
            copy.next = cache[curr.next]
            copy.random = cache[curr.random]
            curr = curr.next
        return cache[head]