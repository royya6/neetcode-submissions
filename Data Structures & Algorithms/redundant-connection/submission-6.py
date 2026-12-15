class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        n = len(edges) + 1
        indegree = [0] * n
        q = deque()

        adj = [[] for _ in range(n)]
        for u, v in edges: 
            indegree[u] += 1
            indegree[v] += 1
            adj[u].append(v)
            adj[v].append(u)

        for i in range(n): 
            if indegree[i] == 1: 
                q.append(i)

        while q: 
            curr = q.popleft()
            indegree[curr] -= 1

            for nbr in adj[curr]: 
                indegree[nbr] -= 1
                if indegree[nbr] == 1:
                    q.append(nbr)

        for u, v in reversed(edges):
            if indegree[u] > 0 and indegree[v] > 0: 
                return [u, v]

        return []