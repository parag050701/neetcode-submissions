class ListNode():
    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.next = None
        self.prev = None
class LRUCache:

    def __init__(self, capacity: int):
        self.cap = capacity
        self.cache = {}
        left = ListNode(0,0)
        right = ListNode(0,0)
        self.front = right
        self.tail = left
        self.tail.next = self.front
        self.front.prev = self.tail
    
    def insert(self, node):
        x = self.front.prev
        x.next = node
        node.next = self.front
        node.prev = x
        self.front.prev = node
    
    def remove(self, node):
        A = node.prev
        C = node.next
        A.next = C
        C.prev = A

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        node = self.cache[key]
        self.remove(node)
        self.insert(node)
        return node.val

    def put(self, key: int, value: int) -> None:
        if key not in self.cache:
            self.cache[key] = ListNode(key, value)
            node = self.cache[key]
            
            self.insert(node)
        else:
            self.cache[key].val = value
            node = self.cache[key]
            self.remove(node)
            self.insert(node)
        if self.cap < len(self.cache):
            node = self.tail.next
            self.remove(node)
            del self.cache[node.key]