# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        pos = {}
        for i, val in enumerate(inorder):
            pos[val] = i
        pre = deque(preorder)
        def build(l,r):
            if l > r:
                return None
            val = pre.popleft()
            mid = pos[val]
            node = TreeNode(val)
            node.left = build( l, mid - 1)
            node.right = build(mid + 1, r)
            return node
        return build(0, len(inorder) - 1)