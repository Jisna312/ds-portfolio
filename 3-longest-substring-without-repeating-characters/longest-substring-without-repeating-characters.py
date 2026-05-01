class Solution(object):
    def lengthOfLongestSubstring(self, s):
        char=set()
        left = 0
        max_length = 0
        for i in range(len(s)):
            while s[i] in char:
                char.remove(s[left])
                left+=1
            char.add(s[i])
            n= len(char)
            max_length = max(n, max_length)
        return max_length