class Solution(object):
    def searchRange(self, nums, target):
        if target not in nums:
            return [-1,-1]
        end=0
        count=0
        for i in range(len(nums)):
            if nums[i]== target:
                count+=1
            elif nums[i]>target:
                break
            end+=1
            
      
       
        return (end-count,end-1)


        