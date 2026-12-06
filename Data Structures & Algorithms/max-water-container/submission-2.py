class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left_hight = 0
        right_hight = len(heights)-1
        volumes = []
        while left_hight <= right_hight:
            print(left_hight, right_hight)
            d = right_hight - left_hight

            volume = d * min(heights[right_hight],heights[left_hight])
            volumes.append(volume)
            if heights[right_hight]<heights[left_hight]:
                    right_hight -= 1
            elif heights[right_hight]>heights[left_hight]:   
                    left_hight += 1
            else:
                right_hight -= 1
                left_hight += 1
        return max(volumes)