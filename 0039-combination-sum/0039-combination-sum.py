class Solution:
    def fun(self,ind,total,nums,subset,target,res):
        if total == target:
            res.append(subset.copy())
            return
        elif total > target:
            return
        elif ind >= len(nums):
            return
        sum = total + nums[ind]
        subset.append(nums[ind])
        self.fun(ind,sum,nums,subset,target,res)
        sum = total
        subset.pop()
        self.fun(ind + 1, sum,nums,subset,target,res)

    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        res = []
        self.fun(0,0,candidates,[],target,res)
        return res
        