# class Solution:
#     def replaceElements(self, arr: List[int]) -> List[int]:
#         lenArr = len(arr)
#         maxVal = -1
#         for i in range(lenArr):
#             if i == 0:
#                 maxVal =  arr[lenArr-1]
#                 arr[lenArr-1] = -1    
#             else :
#                 maxVal_ = max(maxVal, arr[lenArr-(i+1)])  
#                 arr[lenArr-(i+1)] = maxVal
#                 maxVal = maxVal_
#         return arr 

class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        n = len(arr)
        ans = [0] * n
        rightMax = -1
        for i in range(n - 1, -1, -1):
            ans[i] = rightMax
            rightMax = max(arr[i], rightMax)
        return ans        