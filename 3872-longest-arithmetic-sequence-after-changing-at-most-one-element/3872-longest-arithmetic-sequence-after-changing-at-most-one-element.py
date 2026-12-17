class Solution(object):
    def longestArithmetic(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        L = [0] * n
        R = [0] * n
        if n == 1:
            return 1
        L[0] = 1
        for i in range(1,n):
            if i >= 2 and nums[i] - nums[i-1] == nums[i-1] - nums[i-2]:
                L[i] = L[i-1] + 1
            else:
                L[i] = 2    
        R[n-1] = 1
        for i in range(n-2,-1,-1):
            if i + 2 < n and nums[i+1] - nums[i] == nums[i+2] - nums[i+1]:
                R[i] = R[i+1] + 1
            else:
                R[i] = 2 
        ans = 3

        for i in range(n):
            ans = max(ans, L[i], R[i])

            if i > 0:
                ans = max(ans, L[i-1] + 1)

            if i + 1 < n:
                ans = max(ans, R[i+1] + 1)

            if 0 < i < n-1:
                diff = nums[i+1] - nums[i-1]

                if diff % 2 == 0:
                    diff //= 2
                    k = 3

                    if i > 1 and diff == nums[i-1] - nums[i-2]:
                        k += L[i-1] - 1

                    if i < n-2 and diff == nums[i+2] - nums[i+1]:
                        k += R[i+1] - 1

                    ans = max(ans, k)

        return ans
        