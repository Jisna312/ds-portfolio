class Solution(object):
    def containsNearbyDuplicate(self, nums, k):
        numbers = set() 
        for i in range(len(nums)):
            if nums[i] in numbers:
                return True
            numbers.add(nums[i])  

        # Maintain window size<=k
            if len(numbers)>k:
                numbers.remove(nums[i-k])
        return False



            
        

      
        