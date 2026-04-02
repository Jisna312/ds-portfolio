class Solution(object):
    def maxArea(self, height):
        n = len(height)
        max_volume =0
        left = 0
        right = n-1
        while left<right:
            b= abs(right -left)
            h= min( height[right],height[left])
            volume = h*b
            if volume > max_volume:
                max_volume = volume
            if height[left]>height[right]:
                right-=1
            else:
                left+=1
        return max_volume
        