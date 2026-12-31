class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals = sorted(intervals)
        currstart, currend = intervals[0]

        res = []
        i = 1
        for interval in intervals[1:]:
            if currend>=interval[0]:
                currend = max(currend, interval[1])
            else:
                res.append([currstart, currend])
                currstart = interval[0]
                currend = interval[1]
        res.append([currstart, currend])
        return res
