class Solution(object):
    def containsNearbyAlmostDuplicate(self, nums, indexDiff, valueDiff):
        if len(nums)<=1:
            return False
        bucket ={}
        for i in range(len(nums)):
            bucket_id = nums[i]//(valueDiff+1)
            if bucket_id in bucket:
                return True
            if bucket_id-1 in bucket and abs(nums[i]-bucket[bucket_id-1])<=valueDiff:
                return True
            if bucket_id+1 in bucket and abs(nums[i]-bucket[bucket_id+1])<=valueDiff:
                return True
            bucket[bucket_id]=nums[i]
            if i>=indexDiff:
                old_id = nums[i-indexDiff]//(valueDiff+1)
                del bucket[old_id]
        return False
        