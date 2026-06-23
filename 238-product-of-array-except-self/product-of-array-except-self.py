class Solution(object):
    def productExceptSelf(self, nums):
        one_zero=False
        if nums.count(0)==1:
            point = nums.index(0)
            one_zero=True
        total_product =1
        for i in range(len(nums)):
            if one_zero and i==point:
                continue
            total_product*=nums[i]
        result =[]
        if one_zero:
            result=[0]*len(nums)
            result[point]=total_product
            return result
        for x in nums:
            if x!=0:
                result.append(total_product//x)
            else:
                result.append(0)
        return result
        