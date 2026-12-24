# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def dfs(self, root, maximum, minimum):
        if root is None:
            return True
        if minimum < root.val < maximum: 
            x = self.dfs(root.left, root.val, minimum)
            y = self.dfs(root.right, maximum, root.val)
            return x and y 
        else:
            return False
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        maximum = float('inf')
        minimum = float(('-inf'))
        return self.dfs(root, maximum, minimum)