class Solution(object):
    def isAnagram(self, s, t):
        s=list(s)
        l=list(t)
        s=sorted(s)
        l=sorted(l)
        if s==l:
            return True
        else:
            return False
        