class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        path = set()
        done = set()
        graph = {i:[] for i in range(numCourses)}
        for l,r in prerequisites:
            graph[l].append(r)
        order = []
        def dfs(node):
            if node in path:
                return False
            if node in done:
                return True
            path.add(node)
            for nb in graph[node]:
                if not dfs(nb):
                    return False
            path.remove(node)
            done.add(node)
            order.append(node)
            return True
        for c in range(numCourses):
            if not dfs(c):
                return []
        return order