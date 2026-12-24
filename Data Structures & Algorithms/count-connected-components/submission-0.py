class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        graph = {i:[] for i in range(n)}
        for l,r in edges:
            graph[l].append(r)
            graph[r].append(l)
        done = set()
        count = 0
        def dfs(node):
            if node in done:
                return False
            done.add(node)
            for nb in graph[node]:
                dfs(nb)
            return True

        for i in range(n):
            if dfs(i):
                count += 1
        return count