# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def dfs(self, root):
        if root is None:
            return 0
        left = max(0, self.dfs(root.left))
        right = max(0, self.dfs(root.right))
        total = left + right + root.val
        self.best = max(self.best, total)
        return root.val +max(left,right)
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        self.best = float('-inf')
        self.dfs(root)
        return self.best
