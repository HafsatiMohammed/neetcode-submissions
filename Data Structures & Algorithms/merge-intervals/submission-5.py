class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals = sorted(intervals)
        output =[intervals[0]]
        r_last = intervals[0][1]
        for lr in intervals[1:]:
            l, r = lr 
            if l <= r_last and r_last < r:
                l_c, r_c = output.pop()
                output.append([l_c, r])
            elif l>r_last:
                output.append([l, r])
            elif r_last >= r:
                continue 
            r_last = r
        return output 




        