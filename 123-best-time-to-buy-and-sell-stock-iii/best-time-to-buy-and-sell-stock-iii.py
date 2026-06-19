class Solution(object):
    def maxProfit(self, prices):
        n = len(prices)
        left = [0]*n
        right = [0]*n
        min_price_so_far = prices[0]
        max_price_so_far = prices[n-1]
        for i in range(1,len(prices)):
            min_price_so_far = min(min_price_so_far, prices[i])
            left[i] = max(left[i-1],prices[i]-min_price_so_far)
        for j in range(n-2,1,-1):
            max_price_so_far =max(max_price_so_far, prices[j])
            right[j]= max(right[j+1],max_price_so_far- prices[j])
        ans = 0
        for i in range(n):
            ans= max(ans, left[i]+right[i])
        return ans