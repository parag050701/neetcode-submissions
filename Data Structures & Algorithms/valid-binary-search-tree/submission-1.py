# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        minimum = float('-inf')
        maximum = float('inf')
        return self.dfs(root, maximum, minimum)
    def dfs(self, node, maximum, minimum):
        if node is None:
            return True
        if minimum < node.val < maximum:
            left = self.dfs(node.left, node.val, minimum)
            right = self.dfs(node.right, maximum, node.val)
            return left and right
        return False