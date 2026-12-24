class ListNode:
    def __init__(self, key, val):
        self.key = key
        self.next = None
        self.prev = None
        self.val = val
class LRUCache:
    def __init__(self, capacity: int):
        self.cache = {}
        self.cap = capacity
        left = ListNode(0,0)
        right = ListNode(0,0)
        self.tail = left
        self.front = right
        self.tail.next = self.front
        self.front.prev = self.tail
    
    def insert(self, node):
        P = self.front.prev
        P.next = node
        self.front.prev = node
        node.next = self.front
        node.prev = P
    def delete(self, node):
        A = node.prev
        C = node.next
        A.next = C
        C.prev = A

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        node = self.cache[key]
        self.delete(node)
        self.insert(node)
        return self.cache[key].val

    def put(self, key: int, value: int) -> None:
        if key not in self.cache:
            self.cache[key] = ListNode(key, value)
            self.insert(self.cache[key])
        else:
            self.cache[key].val = value
            self.delete(self.cache[key])
            self.insert(self.cache[key])
        if len(self.cache) > self.cap:
            node = self.tail.next
            self.delete(node)
            del self.cache[node.key]
