class Solution(object):
    def rob_house(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        prev =  nums[0]
        prev2 = 0
        for i in range(1,n):
            pick = nums[i]
            if i > 1:
                pick += prev2
            non_pick = 0 + prev
            cur = max(pick, non_pick)
            prev2 = prev
            prev = cur
        return prev 
    def rob(self,valueInHouse):
        n = len(valueInHouse) 
        cur1 = []
        cur2 = []           
        for i in range(n):
            if n == 1:
                return valueInHouse[0]
            if i != 0:
                cur1.append(valueInHouse[i])
            if i != n - 1:
                cur2.append(valueInHouse[i])
        return max(self.rob_house(cur1), self.rob_house(cur2))         
 
        