class Solution(object):
    def lengthOfLastWord(self, s):
        n = len(s)
        count = 0
        for i in range(n-1,-1,-1):
            if s[i]!= ' ':
                count+=1
            elif count>0:
                return count
        return count
        
