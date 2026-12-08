"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        intervals.sort(key=lambda x: x.start)
        starts = list(map(lambda x: x.start, intervals))
        ends = list(map(lambda x: x.end, intervals))
        for i in range(len(starts) - 1):
            if ends[i] > starts[i + 1]:
                return False
        return True