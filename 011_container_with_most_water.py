class Solution:
    def maxArea(self, height: list[int]) -> int:
        left=0
        right=len(height)-1
        maxx=min(height[right], height[left]) * (right - left)
        while left+1!=right:
            if height[left]<height[right]:
                left+=1
            elif height[right]<height[left]:
                right-=1
            else:
                left+=1
            if min(height[right],height[left])*(right-left) > maxx:
                maxx=min(height[right],height[left])*(right-left)
        return maxx