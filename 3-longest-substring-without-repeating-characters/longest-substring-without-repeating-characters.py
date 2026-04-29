class Solution(object):
    def lengthOfLongestSubstring(self, s):
        char_set= set()
        left =0
        max_length = 0
        for i in range(len(s)):
            while s[i] in char_set:
                char_set.remove(s[left])
                left+=1
            max_length = max(max_length,i-left+1)
            char_set.add(s[i])
        return max_length