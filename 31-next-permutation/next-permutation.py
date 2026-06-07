class Solution(object):
    def nextPermutation(self, nums):
        i = len(nums)-1
        j=len(nums)-1
        while i>0:
            if nums[i-1]<nums[i]:
                i-=1
                break
            i-=1
        while j>=i:
            if nums[j]> nums[i]:
                break #j=2
            j-=1
        nums[i],nums[j] = nums[j],nums[i]
        nums[i+1:]=sorted(nums[i+1:]) 
        return nums

