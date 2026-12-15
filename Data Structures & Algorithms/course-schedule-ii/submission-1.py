class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        
        res = []
        graph = {}
        indegree = [0]*numCourses

        for fst, snd in prerequisites: 
            if snd in graph: 
                graph[snd].append(fst)
            else: 
                graph[snd] = [fst]

            indegree[fst] += 1

        # print(graph)
        # print(indegree)

        q = deque()
        for i in range(numCourses): 
            if indegree[i] == 0: 
                q.append(i)

        while q: 
            curr = q.popleft()
            res.append(curr)

            if curr in graph: 
                for adj in graph[curr]:
                    indegree[adj] -= 1
                    if indegree[adj] == 0: 
                        q.append(adj)

            # print(q, indegree, res)
            

        return res if len(res) == numCourses else []
