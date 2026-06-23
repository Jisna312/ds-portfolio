class Solution(object):
    def maxSubArray(self, nums):
        max_sum= float('-inf')
        curr_sum =0
        for x in nums:
            curr_sum=max(curr_sum + x,x)
            max_sum= max(curr_sum,max_sum)
        return max_sum