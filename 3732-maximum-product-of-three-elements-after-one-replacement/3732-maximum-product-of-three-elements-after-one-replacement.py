class Solution(object):
    def maxProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        largest = 0
        second_largest = 0
        product = 0
        for i in range(n):
            cur = abs(nums[i])
            if cur > largest:
                second_largest = largest
                largest = cur
            elif cur > second_largest:
                second_largest = cur
        product = largest * second_largest * 10**5
        return product        
                    
