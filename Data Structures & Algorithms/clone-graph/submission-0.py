"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        old_to_new = {}
        def dfs(node):
            if node in old_to_new:
                return old_to_new[node]
            else:
                copy= Node(node.val)
                old_to_new[node] = copy
            for nb in node.neighbors:
                copy.neighbors.append(dfs(nb))
            return copy
        if node is None:
            return None
        return dfs(node)
