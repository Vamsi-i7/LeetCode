import sys
sys.setrecursionlimit(10**6)
class Solution:
    def fun(self,ind,nums,dp):
        if ind == 0:
            return nums[ind]
        elif ind < 0: 
            return 0
        if dp[ind] != -1:
            return dp[ind]
        p = nums[ind] + self.fun(ind - 2, nums, dp)
        np = self.fun(ind - 1, nums, dp)
        dp[ind] = max(p , np)
        return dp[ind]

    def rob(self, nums: list[int]) -> int:
        n = len(nums)
        if n ==1:
            return nums[0]
        dp = [-1] * n
        ans1 = self.fun(n-2,nums[0:n-1],dp)
        dp = [-1] * n
        ans2 = self.fun(n-2,nums[1:n],dp)
        return max(ans1,ans2)

        