# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if root is None:
            return []
        q = deque([root]) 
        result = []
        while q:
            level = []
            for i in range(len(q)):
                x = q.popleft()
                if x.left is not None:
                    q.append(x.left)
                if x.right is not None: 
                    q.append(x.right) 
                level.append(x.val)
            result.append(level)
        return result
            