class Solution(object):
    def toggleLightBulbs(self, bulbs):
        """
        :type bulbs: List[int]
        :rtype: List[int]
        """
        cnt = [0] * 101
        for x in bulbs:
            cnt[x] += 1
        ans = []
        for i in range(1, 101):
            if cnt[i] & 1:
                ans.append(i)
        return ans
        