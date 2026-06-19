class Solution(object):
    def twoSum(self, nums, target):
        index={}
        for i in range(len(nums)):
            compliment = target - nums[i]
            if compliment in index:
                return (i,index[compliment])
            index[nums[i]] =i