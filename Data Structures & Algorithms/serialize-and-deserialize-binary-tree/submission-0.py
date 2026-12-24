# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        self.result = []
        def recurse(node):
            if node is None:
                self.result.append("N")
                return 
            self.result.append(str(node.val))
            recurse(node.left)
            recurse(node.right)
        recurse(root)
        return ",".join(self.result)
        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        data = data.split(",")
        self.pre = deque(data)
        def build():
            num = self.pre.popleft()
            if num == "N":
                return None
            x = TreeNode(int(num))
            x.left = build()
            x.right = build()
            return x
        return build()