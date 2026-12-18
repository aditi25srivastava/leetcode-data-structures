class Solution(object):
    def minCostClimbingStairs(self, cost):
        """
        :type cost: List[int]
        :rtype: int
        """
        n = len(cost)
        prev = cost[1]
        prev2 = cost[0]
        for i in range(2, n):
            curr =  cost[i] + min(prev, prev2)
            prev2 = prev
            prev = curr
        return min(prev, prev2)     


            

        