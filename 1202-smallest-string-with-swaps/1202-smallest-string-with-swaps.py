class Solution(object):
    def smallestStringWithSwaps(self, s, pairs):
        """
        :type s: str
        :type pairs: List[List[int]]
        :rtype: str
        """
        n = len(s)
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
        for u,v in pairs:
            union(u, v)        
        grps = {}
        for i in range(n):
            root = find_ult_par(i)
            if root not in grps:
                grps[root] = []
            grps[root].append(i)
        res = list(s)
        for root in grps:
            ind = grps[root]
            chrs = [s[i] for i in ind]
            ind.sort()
            chrs.sort()
            for i in range(len(ind)):
                res[ind[i]] = chrs[i]
        return "".join(res)                  