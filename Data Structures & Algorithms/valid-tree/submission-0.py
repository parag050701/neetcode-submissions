class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        graph = {i:[] for i in range(n)}
        for l,r in edges:
            graph[l].append(r)
            graph[r].append(l)
        visited = set()
        def dfs(node, parent):
            if node in visited:
                return False
            visited.add(node)
            for nb in graph[node]:
                if nb == parent:
                    continue
                if not dfs(nb, node):
                    return False
            return True
        return dfs(0, -1) and  len(visited) == n  