class Solution(object):
    def criticalConnections(self, n, connections):
        """
        :type n: int
        :type connections: List[List[int]]
        :rtype: List[List[int]]
        """
        timer = [1]
        vis = [0] * n   
        tin = [0] * n 
        low = [0] * n 
        bridge = []
        adj = [[] for _ in range(n)]
        for u, v in connections:
            adj[u].append(v)
            adj[v].append(u)
        def dfs(node, par):
            vis[node] = 1    
            tin[node] = low[node]= timer[0]
            timer[0] += 1
            for neighbour in adj[node]:
                if neighbour == par:
                    continue
                if vis[neighbour] == 0:
                    dfs(neighbour,node)
                    low[node] = min(low[node], low[neighbour])

                    if low[neighbour] > tin[node]:
                        bridge.append([node, neighbour])
                else:
                    low[node] = min(low[node], tin[neighbour])
        for i in range(n):
            if vis[i] == 0:
                dfs(i, -1)
        return bridge    

            


           



        