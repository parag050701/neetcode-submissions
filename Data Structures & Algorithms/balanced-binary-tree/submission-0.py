# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def height(self, node):
        if node is None:
            return 0
        left = 1 + self.height(node.left)
        right = 1 + self.height(node.right)
        if abs(left - right) > 1:
            self.balance = False
        return max(left, right)
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        self.balance = True
        self.height(root)
        return self.balance