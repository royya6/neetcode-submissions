class DSU :
    def __init__(self, n):
        self.par = list(range(n)) 
        self.size = [1] * n
        self.components = n

    def find(self, x): 
        if self.par[x] != x:
            self.par[x] = self.find(self.par[x])
        
        return self.par[x]

    def union(self, u, v): 
        pu, pv = self.find(u), self.find(v)

        if pu == pv: return False # cycle 

        if self.size[pu] < self.size[pv]: 
            pu, pv = pv, pu

        self.par[pv] = pu
        self.size[pu] += self.size[pv]
        self.components -= 1
        return True

class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:

        dsu = DSU(n)

        for u, v in edges: 
            dsu.union(u, v)

        return dsu.components
        