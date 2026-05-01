class Solution(object):
    def checkInclusion(self, s1, s2):
        from collections import Counter
        k= len(s1)
        n= len(s2)
        if k>n:
            return False
        window = Counter(s2[:k])
        need = Counter(s1)
        if need == window:
            return True
        for i in range(k,n):
            window[s2[i]]+=1
            window[s2[i-k]]-=1
            if window[s2[i-k]]==0:
                del window[s2[i-k]]
            if window == need:
                return True
        return False
