class Solution(object):
    def isHappy(self, n):
        
        sum=set()
        while n!=1:
            m=0
            
            for digit in str(n):
                m+= int(digit)*int(digit)
            if m in sum:
                return False
            else:
                sum.add(m)
                n=m
        return True
       
        
        