class Solution(object):
    def maxSubArray(self, nums):
        total=nums[0]
        curr_sum =0
        for num in nums:
            curr_sum+=num
            if num>= curr_sum:
                curr_sum = num
            
            total = max(total,curr_sum)
        return total
        