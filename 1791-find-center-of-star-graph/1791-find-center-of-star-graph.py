class Solution(object):
    def findCenter(self, edges):
        """
        :type edges: List[List[int]]
        :rtype: int
        """
        um = {}
        n = len(edges)

        for u, v in edges:
            um[u] = um.get(u, 0) + 1
            um[v] = um.get(v, 0) + 1

        for node, degree in um.items():
            if degree == n:
                return node

        return -1

        