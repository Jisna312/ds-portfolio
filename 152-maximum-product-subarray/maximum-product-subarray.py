class Solution(object):
    def maxProduct(self, nums):
        prod=1
        maximum= float('-inf')
        for num in nums:
            prod*=num
            maximum=max(maximum,prod)
            if prod==0:
                prod=1
        prod =1
        for num in reversed(nums):
            prod*=num
            maximum=max(maximum,prod)
            if prod==0:
                prod=1
        return maximum

            

