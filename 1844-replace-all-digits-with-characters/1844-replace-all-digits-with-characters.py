class Solution(object):
    def replaceDigits(self, s):
        """
        :type s: str
        :rtype: str
        """
        n = len(s)
        chars = list(s)
        for i in range(n):
            if i % 2:
                chars[i] = chr(ord(chars[i-1]) + int(chars[i]))
        return "".join(chars)        
                
        