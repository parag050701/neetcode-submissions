class Node:
    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.prev = None
        self.next = None
class LRUCache:

    def __init__(self, capacity: int):
        left = Node(0,0)
        right = Node(0,0)
        self.cache = {}
        self.tail = left
        self.front = right
        self.cap = capacity
        self.tail.next = self.front
        self.front.prev = self.tail
    
    def remove(self, node):
        A = node.prev
        C = node.next
        A.next = C
        C.prev = A

    def insert(self, node):
        X = self.front.prev
        X.next = node
        self.front.prev = node
        node.prev = X
        node.next = self.front
        
        
    def get(self, key: int) -> int:
        if key in self.cache:
            node = self.cache[key]
            self.remove(node)
            self.insert(node)
            return self.cache[key].val
        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.cache[key].val = value 
            node = self.cache[key]
            self.remove(node)
            self.insert(node)
        else:
            self.cache[key] = Node(key, value)
            node = self.cache[key]
            self.insert(node)

        if len(self.cache) > self.cap:
            node = self.tail.next
            self.remove(node)
            del self.cache[node.key]