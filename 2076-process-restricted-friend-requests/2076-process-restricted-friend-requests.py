class Solution(object):
    def friendRequests(self, n, restrictions, requests):
        """
        :type n: int
        :type restrictions: List[List[int]]
        :type requests: List[List[int]]
        :rtype: List[bool]
        """
        p = [i for i in range(n)]
        r = [0] * n
        def find_ult_par(node):
            if  node == p[node]:
                return node
            p[node] = find_ult_par(p[node])
            return p[node]
        def union(u, v):
            u = find_ult_par(u)
            v = find_ult_par(v)
            if u == v:
                return
            if r[u] < r[v] :
                p[u] = v
            elif r[v] < r[u]:
                p[v]  = u
            else:
                p[v] = u
                r[u] += 1 
        res = []
        for u, v in requests:
            pu = find_ult_par(u)
            pv = find_ult_par(v)
            if pu == pv:
                res.append(True)
                continue
            ok = True
            for x, y in restrictions:
                px = find_ult_par(x)
                py = find_ult_par(y)
                if px == pu and py == pv or px == pv and py == pu:
                    ok = False
                    break
            if ok:
                union(u,v)
            res.append(ok)
        return res    

