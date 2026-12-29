class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals  = sorted(intervals)
        minIntervals = 0
        start = intervals[0][0]
        end =intervals[0][1]
        for start_i, end_i in intervals[1:]:
            if start_i < end:
                minIntervals +=1
                end = min(end, end_i)
            else:
                end = end_i
        return minIntervals

        