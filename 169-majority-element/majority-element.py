class Solution(object):
    def majorityElement(self, nums):
        target = len(nums)/2 
        count ={}
        for x in nums:
            if x in count:
                count[x]+=1
            else:
                count[x]=1
            if count[x]>target:
                return x
        