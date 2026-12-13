class Solution(object):
    def convert(self, s, numRows):
        """
        :type s: str
        :type numRows: int
        :rtype: str
        """
        n = len(s)
        if numRows == 1 or numRows >= n:
            return s
        rows = 0
        rows = [[] for _ in range(numRows)]
        cur_row = 0
        dire = 1
        for char in s:
            rows[cur_row].append(char)
            if cur_row == numRows - 1:
                dire = -1
            elif cur_row == 0:
                dire = 1
            cur_row = cur_row + dire
        return "".join("".join(row) for row in rows)          
        