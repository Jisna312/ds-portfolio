class Solution(object):
    def checkInclusion(self, s1, s2):
        from collections import Counter
        k = len(s1)
        n=len(s2)
        if k>n:
            return False
        need = Counter(s1)
        window = Counter(s2[:k])
        if need == window:
            return True
        for i in range(k,n):
            window[s2[i]]+=1
            left=s2[i-k]
            window[left]-=1

            if window[left]==0:
                del window[left]
            if need == window:
                return True
        return False