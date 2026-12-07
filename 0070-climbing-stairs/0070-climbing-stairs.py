class Solution:
    def climbStairs(self, n: int) -> int:
        p = 1
        p2 = 1

        for i in range(2,n+1):
            cur = p + p2
            p2 = p
            p = cur
        return p 
        