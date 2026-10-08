class Solution(object):
    def maxProfit(self, prices):
        current_profit=0
        buy=prices[0]
        for i in range(len(prices)):
            if prices[i]<buy:
                buy=prices[i]
            else: 
                profit= prices[i]-buy
                current_profit = max(current_profit,profit)

        return current_profit
        
        