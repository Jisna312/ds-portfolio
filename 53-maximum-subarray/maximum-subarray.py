class Solution(object):
    def maxSubArray(self, nums):
        max_sum= float('-inf')
        current = 0
        for i in range(len(nums)):
            current = max(current+nums[i],nums[i])
            max_sum= max(max_sum,current)
        return max_sum
            

        