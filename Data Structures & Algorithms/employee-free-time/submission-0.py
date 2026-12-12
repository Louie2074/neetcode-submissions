"""
# Definition for an Interval.
class Interval:
    def __init__(self, start: int = None, end: int = None):
        self.start = start
        self.end = end
"""

class Solution:
    def employeeFreeTime(self, schedule: '[[Interval]]') -> '[Interval]':
        schedules = []
        
        for schedule in schedule:
            for interval in schedule:
                schedules.append(interval)
        schedules.sort(key=lambda x: x.start)

        merged = [schedules[0]]
        for interval in schedules:
            if interval.start <= merged[-1].end:
                merged[-1].end = max(interval.end, merged[-1].end)
            else:
                merged.append(interval)
        
        res = []

        for i in range(1, len(merged)):
            prev = merged[i-1].end
            curr = merged[i].start
            res.append(Interval(prev,curr))
        return res

        
        