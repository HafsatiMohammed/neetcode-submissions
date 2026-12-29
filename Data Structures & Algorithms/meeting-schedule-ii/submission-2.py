import heapq

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        intervals.sort(key=lambda i: i.start)
        hashRoom = []
        rooms = 0

        def checkroom(start, end):
            if hashRoom and start >= hashRoom[0]:
                heapq.heapreplace(hashRoom, end)
                return True
            return False

        for interval in intervals:
            if not checkroom(interval.start, interval.end):
                heapq.heappush(hashRoom, interval.end)
                rooms += 1

        return rooms