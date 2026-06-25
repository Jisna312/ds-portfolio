from collections import Counter 
class Solution(object):
    def groupAnagrams(self, strs):
        count={}
        for x in strs:
            key = "".join(sorted(x))
            if key not in count:
                count[key] = []

            count[key].append(x)
          
        return list(count.values())

        
        