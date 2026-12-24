class Solution(object):
    def rob(self, nums):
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

        