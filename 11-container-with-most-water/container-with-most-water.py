class Solution(object):
    def maxArea(self, height):
        max_water = float('-inf')
        n = len(height)
        l,r =0,n-1
        while l<r:
            h = min(height[l],height[r])
            b = r-l
            volume = b*h
            max_water= max(max_water,volume)
            if height[l]<height[r]:
                l+=1
            else:
                r-=1
        return max_water
        