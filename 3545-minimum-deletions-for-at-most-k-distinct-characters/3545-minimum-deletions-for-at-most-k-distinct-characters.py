class Solution(object):
    def minDeletion(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        n = len(s)
        ans = 0
        freq = {}
        count = 0
        for char in s:
            freq[char] = freq.get(char,0) + 1
            count = len(freq)
        if count <= k:
            return 0
        freq_val = sorted(freq.values())
        remove_count = count - k
        for i in range(remove_count):
            ans += freq_val[i]
            
        return ans        