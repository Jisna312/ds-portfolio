class Solution(object):
    def maxSubArray(self, nums):
        max_sum= float('-inf')
        current = 0
        for i in range(len(nums)):
            current+= nums[i]
            if i>0:
                start =nums[i]
                if current<=start:
                    current = start
            max_sum= max(max_sum,current)
        return max_sum
            

        