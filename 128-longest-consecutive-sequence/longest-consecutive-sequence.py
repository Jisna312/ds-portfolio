class Solution(object):
    def longestConsecutive(self, nums):
        if len(nums)<1:
            return 0
        nums = sorted(nums)
        count =1
        max_length=1
        for i in range(1,len(nums)):
            if nums[i]==nums[i-1]+1:
                count+=1
                max_length=max(count,max_length)
            elif nums[i]==nums[i-1]:
                continue
            else:
                count =1
        return max_length