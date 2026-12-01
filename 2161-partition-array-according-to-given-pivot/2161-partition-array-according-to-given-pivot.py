class Solution:
    def pivotArray(self, nums: list[int], pivot: int) -> list[int]:
        l = []
        e = []
        g = []

        for i in range(len(nums)):
            if nums[i] < pivot:
                l.append(nums[i])
        for j in range(len(nums)):
            if nums[j] > pivot:
                g.append(nums[j])
        for k in range(len(nums)):
            if nums[k] == pivot:
                e.append(nums[k])

        return l+e+g
            
        