class Solution(object):
    def threeSum(self, nums):
        nums = sorted(nums)
        output = set() 
        for i in range(len(nums)):
            left = i+1
            right = len(nums)-1
            while left<right:
                sum = nums[i]+nums[left] + nums[right]
                if sum>0:
                    right-=1
                elif sum<0:
                    left+=1
                else:
                    result = [nums[i],nums[left],nums[right]]
                    output.add(tuple(result))
                    left+=1
                    right-=1
        return list(output)
