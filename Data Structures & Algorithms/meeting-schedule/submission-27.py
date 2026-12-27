class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        # Sort intervals by their start time
        intervals.sort(key=lambda interval: interval.start)
        
        # Check adjacent intervals
        for i in range(len(intervals) - 1):
            if intervals[i].end > intervals[i + 1].start:
                return False
                
        return True