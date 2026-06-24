class Solution(object):
    def majorityElement(self, nums):
        target = len(nums)/3
        output =[]
        count = {}
        for x in nums:
            if x in output:
                continue
            if x in count:
                count[x]+=1
            else:
                count[x]=1
            if count[x]>target:
                output.append(x)
        return output        
        