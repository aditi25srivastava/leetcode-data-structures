class Solution(object):
    def appealSum(self, s):
        """
        :type s: str
        :rtype: int
        """
        n = len(s)
        total = n * (n + 1) // 2
        last = [-1] * 26
        bad = [0] * 26

        for i, ch in enumerate(s):
            c = ord(ch) - 97
            gap = i - last[c] - 1
            bad[c] += gap * (gap + 1) // 2
            last[c] = i

        ans = 0
        for c in range(26):
            gap = n - last[c] - 1
            bad[c] += gap * (gap + 1) // 2
            ans += total - bad[c]
        return ans