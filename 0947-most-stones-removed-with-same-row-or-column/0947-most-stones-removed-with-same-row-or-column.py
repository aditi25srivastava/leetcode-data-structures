class DisjointSet:
    def __init__(self, total_nodes):
        self.p = [i for i in range(total_nodes)]
        self.r = [0] * total_nodes
    def find_ult_par(self,node):
        if  node == self.p[node]:
            return node
        self.p[node] = self.find_ult_par(self.p[node])
        return self.p[node]
    def union(self,u, v):
        u = self.find_ult_par(u)
        v = self.find_ult_par(v)
        if u == v:
            return
        if self.r[u] < self.r[v] :
            self.p[u] = v
        elif self.r[v] < self.r[u]:
            self.p[v]  = u
        else:
            self.p[v] = u
            self.r[u] += 1 

class Solution(object):
    def removeStones(self, stones):
        """
        :type stones: List[List[int]]
        :rtype: int
        """
        n = len(stones)
        maxRow = 0
        maxCols = 0
        for stone in stones:
            maxRow = max(maxRow, stone[0])
            maxCols = max(maxCols, stone[1])
        offset = maxRow + 1    
        ds = DisjointSet(maxRow + maxCols + 2)
        stoneNodes = set()
        for stone in stones:
            nodeRow = stone[0]
            nodeCols = offset + stone[1]
            ds.union(nodeRow,nodeCols)
            stoneNodes.add(nodeRow)
            stoneNodes.add(nodeCols)
        count = 0
        for node in stoneNodes:
            if ds.find_ult_par(node) == node:
                count += 1
        return n - count              


