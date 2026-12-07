class Solution:
    def fun(self,ind,dp,nums):
        if ind == 0:
            return nums[ind]
        elif ind < 0:
            return 0
        if dp[ind] != -1:
            return dp[ind]
        pick = nums[ind] + self.fun(ind - 2,dp,nums)
        n_pick = 0 + self.fun(ind - 1,dp,nums)
        dp[ind] = max(pick,n_pick)
        return dp[ind]

    def rob(self, nums: list[int]) -> int:
        ind = len(nums) - 1
        dp = [-1] * len(nums)
        return self.fun(ind,dp,nums)

         