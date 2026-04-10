class Solution(object):
    def longestConsecutive(self, nums):
       
        if not nums:
            return 0
        nums = sorted(nums)
        length =1
        max_length=1
        n = len(nums)
       
        for i in range(len(nums)-1):
            if (nums[i+1]-1 == nums[i]) :
                length+=1
            elif nums[i]!=nums[i+1]:
                length=1
            max_length=max(max_length,length)

        max_length=max(max_length,length)       
        return max_length
    


        