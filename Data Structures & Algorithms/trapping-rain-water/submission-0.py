class Solution:
    def trap(self, height: List[int]) -> int:
        lenH = len(height)
        l, r = 0 , lenH-1 
        lmax, rmax = height[l],height[r]
        maxVolume = 0
        while l<r :
            if lmax < rmax:
                l+=1
                lmax = max(lmax, height[l])
                maxVolume += lmax-height[l]
            else:
                r-=1
                rmax = max(rmax, height[r])
                maxVolume += rmax-height[r]
        return maxVolume 


    


        


        