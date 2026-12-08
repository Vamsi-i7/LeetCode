
class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        words = set(wordDict)
        n = len(s)
        dp = [-1] * n

        def fun(ind):
            if ind == n:
                return True

            if dp[ind] != -1:
                return dp[ind]

            for i in range(ind, n):
                word = s[ind:i+1]

                if word in words:
                    if fun(i + 1):
                        dp[ind] = True
                        return True

            dp[ind] = False
            return False

        return fun(0)
