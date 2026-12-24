# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def dfs(self, root, k):
        if root is None:
            return
        left = self.dfs(root.left, k)
        self.counter += 1
        if self.counter == k:
            self.found = root.val
        right = self.dfs(root.right, k)
        return self.counter
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        self.counter = 0
        self.found = 0
        self.dfs(root,k)
        return self.found