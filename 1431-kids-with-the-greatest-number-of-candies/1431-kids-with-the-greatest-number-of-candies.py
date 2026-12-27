class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        max_candies = max(candies)
        res = []
        for cd in candies:
            res.append(cd + extraCandies >= max_candies)
        return res