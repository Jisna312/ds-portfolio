class Solution(object):
    def nextPermutation(self, nums):

        n = len(nums)
        i=n-2
        while i>=0 and nums[i+1]<=nums[i]:
            i-=1
        j=n-1
        while j>=0 and nums[j]<=nums[i]:
            j-=1
        nums[i],nums[j] = nums[j], nums[i]
        nums[i+1:] = sorted(nums[i+1:])
        return nums
