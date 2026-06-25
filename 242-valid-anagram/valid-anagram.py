class Solution(object):
    def isAnagram(self, s, t):
        count = [0]*26
        for x in s:
            count[ord(x)-ord('a')]+=1
        for y in t:
            count[ord(y)-ord('a')]-=1
        for x in  count:
            if x!=0:     
                return False
        return True