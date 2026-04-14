class Solution(object):
    def twoSum(self, nums, target):
      indices = {}
      n = len(nums)
      for i in range(n):
        complement = target - nums[i]
        if complement in indices:
            return(indices[complement],i)
        indices[nums[i]] = i

       
