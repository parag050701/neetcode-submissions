class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        path = set()
        done = set()
        graph = { i:[] for i in range(numCourses)}
        for l, r in prerequisites:
            graph[l].append(r)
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
            return True
        
        for c in range(numCourses):
            if not dfs(c):
                return False
        return True
        