class Solution(object):
    def resultingString(self, s):
        """
        :type s: str
        :rtype: str
        """
        n = len(s)
        stack = []
        for i in range(n):
            curr = s[i]
            if stack:
                top = stack[-1]
                if abs(ord(top) - ord(curr)) == 1 or abs(ord(top) - ord(curr)) == 25:
                    stack.pop()
                else:        
                    stack.append(curr)
            else:        
                stack.append(curr)       
        return "".join(stack)            