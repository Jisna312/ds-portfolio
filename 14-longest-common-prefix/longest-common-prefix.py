class Solution(object):
    def longestCommonPrefix(self, strs):
        '''
        if not strs:
            return ""
        
        for i in range(len(strs[0])):
            char = strs[0][i]
            
            for s in strs[1:]:
                if i >= len(s) or s[i] != char:
                    return strs[0][:i]
        
        return strs[0]




        '''
        prefix= strs[0]
        for s in strs[1:]:
            while prefix and not s.startswith(prefix):
                prefix = prefix[:-1]
                if prefix == "":
                    return ""
        return prefix
            
          
