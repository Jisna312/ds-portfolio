class Solution(object):
    def threeSum(self, nums):
        nums = sorted(nums)
        result = set()
        for i in range(len(nums)):
            k= -nums[i]
            l=i+1
            r= len(nums)-1
            while l<r:
                if nums[l]+nums[r]>k:
                    r-=1
                elif nums[l]+nums[r]<k:
                    l+=1
                else:
                    triplet = tuple(sorted([nums[l],nums[r],-k]))
                    result.add(triplet) 
                    l += 1
                    r -= 1

                    while l < r and nums[l] == nums[l-1]:
                        l += 1

                    while l < r and nums[r] == nums[r+1]:
                        r -= 1
                      
        return [list(x) for x in result]   
