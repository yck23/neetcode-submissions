"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        intervals.sort(key=lambda interval:interval.start)
        intervalList = []
        for interval in intervals:
            intervalList.append(interval.start)
            intervalList.append(interval.end)
        
        # print(intervalList)
        
        if len(intervalList)==0:
            return True
        t0=intervalList[0]-1
        for t1 in intervalList:
            # print(t0, t1)
            if t1<t0:
                return False
            t0=t1
        return True