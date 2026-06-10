class Solution(object):
    def reverse(self, x):
        if x==0:
            return x
        sign =x//abs(x)
        x = abs(x)
        reversed = 0
        while x>0:
            reversed = reversed*10+ x%10
            x=x//10
        if -2**31<reversed<2**31:
            return reversed*sign
        else:
            return 0      