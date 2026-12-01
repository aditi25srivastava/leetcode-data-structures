class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        count = 0
        low = 1
        high = min(a,b,c) * n
        while low < high:
            mid = low + (high - low) // 2
            count = self.countUgly(mid,a,b,c)
            if count >= n:
                high = mid
            else:
                low = mid + 1
        return low
    def countUgly(self,mid, a,b,c):
        count = (
            mid // a
            + mid // b
            + mid // c
            - mid // math.lcm(a, b)
            - mid // math.lcm(a, c)
            - mid // math.lcm(b, c)
            + mid // math.lcm(a, b, c)
        )
          
        return count                
                    
        