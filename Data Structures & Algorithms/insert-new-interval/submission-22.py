class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        left, right = [], []
        s, e = newInterval
        
        for interval in intervals:
            # If the current interval is completely to the left
            if interval[1] < s:
                left.append(interval)
            # If the current interval is completely to the right
            elif interval[0] > e:
                right.append(interval)
            # Otherwise, there is an overlap! Merge them.
            else:
                s = min(s, interval[0])
                e = max(e, interval[1])
                
        return left + [[s, e]] + right