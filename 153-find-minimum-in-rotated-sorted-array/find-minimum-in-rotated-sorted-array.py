class Solution(object):
    def findMin(self, nums):
        left,right =0,len(nums)-1
        minimum = float('inf')
        
        while left<=right:
            mid = (left+ right)//2
            if nums[left]<=nums[mid]:
                curr_min= nums[left]
                left=mid+1
          

            else:
                curr_min=nums[mid]
                right=mid-1
            minimum = min(curr_min,minimum)
        return minimum