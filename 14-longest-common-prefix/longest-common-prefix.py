class Solution(object):
    def longestCommonPrefix(self, strs):
        if not strs:
            return ""
       
        n = len(strs)
        i=0
        prefix= strs[0]
        for s in strs[1:]:
            while prefix and not s.startswith(prefix):
                prefix = prefix[:-1]
                if prefix == "":
                    return ""
        return prefix
            
            
