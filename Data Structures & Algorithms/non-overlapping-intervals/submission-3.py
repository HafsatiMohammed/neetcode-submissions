class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals  = sorted(intervals)
        minIntervals = 0
        end =intervals[0][1]
        for start_i, end_i in intervals[1:]:
            if start_i < end:
                minIntervals +=1
                end = min(end, end_i)
            else:
                end = end_i
        return minIntervals

# explore other solutions 
# class Solution:
#     def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
#         intervals.sort()
#         def dfs(i, prev):
#             if i == len(intervals):
#                 return 0
#             res = dfs(i+1, prev)    
#             if prev == -1 or intervals[prev][1] <= intervals[i][0]:
#                 res = max(res, 1 + dfs(i+1, i))
#             return res 
#         return len(intervals) - dfs(0,-1)
            



        