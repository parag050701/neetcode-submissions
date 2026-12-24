# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def dfs(self, root, maximum):
        if root is None:
            return 0
        if root.val >= maximum:
            good = 1
        else:
            good = 0
        maximum = max(root.val, maximum) 
        left = self.dfs(root.left, maximum)
        right = self.dfs(root.right, maximum)
        return good + left + right
    def goodNodes(self, root: TreeNode) -> int:
        return self.dfs(root, root.val)