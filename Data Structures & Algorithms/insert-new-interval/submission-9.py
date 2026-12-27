class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        # 1. Find where newInterval fits by looking at the start/end values
        left = []
        right = []
        s, e = newInterval
        
        for interval in intervals:
            if interval[1] < s:
                # Completely to the left of the new interval
                left.append(interval)
            elif interval[0] > e:
                # Completely to the right of the new interval
                right.append(interval)
            else:
                # Overlaps! Absorb it into s and e
                s = min(s, interval[0])
                e = max(e, interval[1])
                
        return left + [[s, e]] + right