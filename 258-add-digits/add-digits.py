class Solution(object):
    def addDigits(self, num):
        total = num
        num = [int(d) for d in str(total)]
        while len(num)>1:
            total = sum(num)
            num = [int(d) for d in str(total)]
        return total
        