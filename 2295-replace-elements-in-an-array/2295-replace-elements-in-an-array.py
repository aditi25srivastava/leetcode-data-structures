class Solution(object):
    def arrayChange(self, nums, operations):
        """
        :type nums: List[int]
        :type operations: List[List[int]]
        :rtype: List[int]
        """
        n = len(nums)
        map = {}
        old = operations[0]
        new = operations[1]
        for i in range(n):
            map[nums[i]] = i
        for [old , new] in operations:
            i = map[old]
            nums[i] = new
            del map[old]
            map[new] = i
        return nums        

        