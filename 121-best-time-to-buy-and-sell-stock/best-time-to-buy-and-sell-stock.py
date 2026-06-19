class Solution(object):
    def maxProfit(self, prices):
        profit = 0
        min_price_so_far = prices[0]
        for i in range(len(prices)):
            profit_i = prices[i]- min_price_so_far
            min_price_so_far = min(prices[i], min_price_so_far)
            profit = max(profit,profit_i)
        return profit       
        