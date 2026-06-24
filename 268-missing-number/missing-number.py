class Solution(object):
    def missingNumber(self, nums):
        for x in range(len(nums)+1):
            if x not in nums:
                return x
        