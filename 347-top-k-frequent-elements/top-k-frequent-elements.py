class Solution(object):
    def topKFrequent(self, nums, k):
        count = {}

        for x in nums:
            count[x] = count.get(x, 0) + 1

        bucket = [[] for _ in range(len(nums)+1)]
        for key,freq in count.items():
            bucket[freq].append(key)

        

        output = []
        for freq in range(len(nums),-1,-1):
            for x in bucket[freq]:
                output.append(x)
                if len(output)==k:
                    return output