class Solution(object):
    def intToRoman(self, num):
        value =[1000,900,
            500,400,
            100,90,
            50,40,
            10,9,
            5,4,1]
        symbols = ["M","CM",
                "D","CD",
                "C","XC",
                "L","XL",
                "X","IX",
                "V","IV","I"]
        roman =""

        i=0
        while num>0:
            if num>=value[i]:
                roman = roman + symbols[i]
                num= num-value[i]
            else:
                i+=1
        return roman

