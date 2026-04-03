class Solution(object):
    def romanToInt(self, s):
        map= {
        "I" :1, 
       "V":5, 
       "X":10, 
       "L":50, 
       "C":100, 
       "D":500, 
       "M":1000}
 
        value=0
        i=0
        n=len(s)
        while i<n:

            if i!=n-1 and map[s[i]]<map[s[i+1]]:
                value+= (map[s[i+1]]- map[s[i]])
                i+=2
            else:
                value+=map[s[i]]
                i+=1
        return value

        