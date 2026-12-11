class Solution(object):
    def canMakeSubsequence(self, s, t):
        n = len(s)
        m = len(t)

        if n > m:
            return False

        if n == 1:
            return True
        pref = [m] * n
        j = 0

        for i in range(n):
            if j >= m:
                break

            while j < m and t[j] != s[i]:
                j += 1

            if j < m:
                pref[i] = j
                j += 1

        suff = [-1] * n

        j = m - 1

        for i in range(n - 1, -1, -1):
            if j < 0:
                break

            while j >= 0 and t[j] != s[i]:
                j -= 1

            if j >= 0:
                suff[i] = j
                j -= 1

        for i in range(n):
            left = -1 if i == 0 else pref[i - 1]
            right = m if i == n - 1 else suff[i + 1]

            if left + 1 < right:
                return True

        return False