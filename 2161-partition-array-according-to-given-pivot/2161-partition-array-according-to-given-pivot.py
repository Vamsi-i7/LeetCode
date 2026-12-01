class Solution:
    def pivotArray(self, nums: list[int], pivot: int) -> list[int]:
        l = []
        e = []
        g = []

        for i in range(len(nums)):
            if nums[i] < pivot:
                l.append(nums[i])
            if nums[i] > pivot:
                g.append(nums[i])
            if nums[i] == pivot:
                e.append(nums[i])


        return l+e+g
            
        