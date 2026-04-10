class Solution(object):
    def longestConsecutive(self, nums):
        nums = sorted(nums)
        length =1
        max_length=0
        n = len(nums)
        if not nums:
            return max_length
       
        for i in range(len(nums)-1):
            if (nums[i+1]-1 == nums[i]) :
                length+=1
            elif nums[i]!=nums[i+1]:
                length=1
            max_length=max(max_length,length)

        max_length=max(max_length,length)       
        return max_length
    


        