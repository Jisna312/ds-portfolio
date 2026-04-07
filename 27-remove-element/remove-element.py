class Solution(object):
    def removeElement(self, nums, val):
        n= len(nums)
        nums.sort()
        i=n-1
        number =0
        for j in range(n):
            if nums[j]== val:
                nums[j]= nums[i]
                i-=1
            else:
                number+=1
        return (number)