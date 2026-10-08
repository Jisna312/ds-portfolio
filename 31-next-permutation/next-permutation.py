class Solution(object):
    def nextPermutation(self, nums):
        current = len(nums)-1
        i = len(nums)-1
        while i>0:
            if nums[i]>nums[i-1]:
                while current>i-1:
                    if nums[current]>nums[i-1]:
                        nums[i-1],nums[current]=nums[current],nums[i-1]
                        nums[i:]=sorted(nums[i:])
                        return nums
                    else:
                        current-=1

                

            else:
                i-=1
        return nums.sort()

        
        