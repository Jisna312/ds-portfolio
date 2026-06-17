class Solution(object):
    def sampleStats(self, count):
        minimum =-1
        maximum = -1
        mean =0
        even = False
        sum_i =0
        median = -1
        median_left = False
        n = sum(count)
        median_id = n//2
        if n%2 ==0:
            even = True
            
        else:
            median_id+=1

        for i in range(256):
            if count[i]>0 and minimum<0:
                minimum = i
            if count[i]>0:
                maximum = i
            mean += i* (count[i]/float(sum(count)))

            sum_i +=count[i]
            if count[i]>0 and median_left and even:
                median+= 0.5*i
                median_left = False

            
            if not even and sum_i>= median_id and median<0:
                median =i
            if  sum_i> median_id and median<0 :
                median = i 
            elif sum_i==median_id and median<0 : 
                median = 0.5*i
                median_left = True
            


        mode = count.index(max(count))
        
        
        return [minimum,maximum,mean,median,mode]
            