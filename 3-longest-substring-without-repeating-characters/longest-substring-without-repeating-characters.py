class Solution(object):
    def lengthOfLongestSubstring(self, s):
        
        max_length=0
        char_set =set()
        left = 0
        
        for i in range(len(s)):
            while s[i] in char_set:
                 char_set.remove(s[left])
                 left+=1
            char_set.add(s[i])
            max_length = max(max_length,i-left+1)
        return max_length


            

        