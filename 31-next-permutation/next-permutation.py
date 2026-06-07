class Solution(object):
    def nextPermutation(self, nums):
        if len(nums)<2:
            return nums
        i = len(nums)-1
        while i>0:
            i-=1
            if nums[i]<nums[i+1]:
                break

        if i==0 and nums[i]>=nums[i+1]:
            
            return nums.sort()

        j = len(nums)-1
        while nums[i]>= nums[j] and j>i:
            j-=1
        nums[i],nums[j]=nums[j],nums[i]
        nums[i+1:] = sorted(nums[i+1:])
        return nums

