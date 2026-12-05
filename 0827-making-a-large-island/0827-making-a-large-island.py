class Solution(object):
    def largestIsland(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        
class Solution(object):
    def largestIsland(self, grid):
        n = len(grid)
        N = n * n

        p = [i for i in range(N)]
        size = [1] * N

        def find_ult_par(node):
            if node == p[node]:
                return node

            p[node] = find_ult_par(p[node])
            return p[node]

        def union(u, v):
            u = find_ult_par(u)
            v = find_ult_par(v)

            if u == v:
                return

            if size[u] < size[v]:
                u, v = v, u

            p[v] = u
            size[u] += size[v]

        dr = [-1, 1, 0, 0]
        dc = [0, 0, -1, 1]

        # Step 1: Build existing islands
        for row in range(n):
            for col in range(n):

                if grid[row][col] == 0:
                    continue

                curr_node = row * n + col

                for k in range(4):
                    newr = row + dr[k]
                    newc = col + dc[k]

                    if 0 <= newr < n and 0 <= newc < n:
                        if grid[newr][newc] == 1:
                            adj_node = newr * n + newc
                            union(curr_node, adj_node)

        # Step 2: Try converting each zero into one
        mx = 0

        for row in range(n):
            for col in range(n):

                if grid[row][col] == 1:
                    root = find_ult_par(row * n + col)
                    mx = max(mx, size[root])
                    continue

                comp = set()
                total_len = 1

                for k in range(4):
                    newr = row + dr[k]
                    newc = col + dc[k]

                    if 0 <= newr < n and 0 <= newc < n:
                        if grid[newr][newc] == 1:
                            adj_node = newr * n + newc
                            root = find_ult_par(adj_node)
                            comp.add(root)

                for root in comp:
                    total_len += size[root]

                mx = max(mx, total_len)

        return mx
