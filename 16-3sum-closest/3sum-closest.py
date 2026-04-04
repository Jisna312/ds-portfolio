class Solution(object):
    def threeSumClosest(self, nums, target):
        nums.sort()
        n = len(nums)
        curr_sum = float('inf')
        for i in range(n-2):
            left, right = i+1,n-1
            while left<right:
                sum= nums[i]+nums[left]+nums[right]
                if abs(sum-target)<abs(curr_sum-target):
                    curr_sum = sum
                if sum<target:
                    left+=1
                elif sum>target:
                    right-=1
                else:
                    return curr_sum
        return curr_sum

        