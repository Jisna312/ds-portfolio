class Solution(object):
    def lengthOfLongestSubstring(self, s):
        max_length =0
        char = set()
        left =0
        for i in range(len(s)):
            while s[i] in  char:
                char.remove(s[left])
                left+=1
            char.add(s[i])
            max_length = max(len(char),max_length)
        return max_length