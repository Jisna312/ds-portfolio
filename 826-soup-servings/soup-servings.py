import math

class Solution(object):
    def soupServings(self, n):
       
        if n >= 4500:
            return 1.0
        

        n = int(math.ceil(n / 25.0))
        memo = {}

        def dp(a, b):
            if a <= 0 and b <= 0:
                return 0.5
            if a <= 0:
                return 1.0
            if b <= 0:
                return 0.0

            if (a, b) in memo:
                return memo[(a, b)]

            ans = 0.25 * (
                dp(a - 4, b) +
                dp(a - 3, b - 1) +
                dp(a - 2, b - 2) +
                dp(a - 1, b - 3)
            )

            memo[(a, b)] = ans
            return ans

        return dp(n, n)
        