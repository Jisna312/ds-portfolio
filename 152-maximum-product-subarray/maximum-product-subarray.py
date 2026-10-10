class Solution(object):
    def maxProduct(self, nums):
        max_prod =1
        min_prod = 1
        result = nums[0]
        for num in nums:
            a=max_prod*num
            b= min_prod*num
            c= num
            max_prod = max(a,b,c)
            min_prod =min(a,b,c)
            result = max(result,max_prod)
        return result
            

