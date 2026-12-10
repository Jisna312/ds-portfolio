class Solution(object):
    def maxSubArray(self, nums):
        max_sum = float('-inf')
        sum =0
        for x in nums:
            sum = sum+x
            
            if sum<x:
                sum=x
            max_sum = max(max_sum,sum)
        return max_sum
        