class Solution(object):
    def containsNearbyDuplicate(self, nums, k):
        store = set()
        if  len(nums)<=1:
            return False
        for i in range(len(nums)):

            if nums[i] in store:
                return True
            store.add(nums[i])
            if len(store)>k:
                store.remove(nums[i-k])
            
        return False



            
        

      
        