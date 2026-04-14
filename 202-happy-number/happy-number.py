class Solution(object):
    def isHappy(self, n):
        
        sum=[]
        while n!=1:
            m=0
            
            for digit in str(n):
                m+= int(digit)*int(digit)
            if m in sum:
                return False
            else:
                sum.append(m)
                n=m
        return True
       
        
        