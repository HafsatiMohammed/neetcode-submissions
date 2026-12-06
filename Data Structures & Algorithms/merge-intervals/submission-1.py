class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key = lambda i:i[0])
        output = [intervals[0]]

        for interval in intervals[1:]:
            last_interval =output[-1]
            if interval[0] <= last_interval[1]  :
                if interval[1] < last_interval[1]:
                    output[-1] = [last_interval[0], last_interval[1]]
                else:
                    output[-1] = [last_interval[0], interval[1]]
            else:
                output.append(interval)
        return output
