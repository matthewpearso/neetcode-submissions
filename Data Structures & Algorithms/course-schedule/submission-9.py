class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:

        if not prerequisites:
            return True

        adj = {i: [] for i in range(numCourses)}
        for a, b in prerequisites:
            adj[a].append(b)
        
        visited = set()

        def dfs(cur):
            if cur in visited:
                return False
            if cur not in adj:
                return True

            visited.add(cur)
            for a in adj[cur]:
                if not dfs(a):
                    return False
            visited.remove(cur)
            adj[cur] = []

            return True

        for i in range(numCourses):
            if not dfs(i):
                return False
        
        return True

        