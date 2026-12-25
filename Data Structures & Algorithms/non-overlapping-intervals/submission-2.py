class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort()
        kept = None
        count = 0
        for interval in intervals:
            if kept is None:
                kept = interval
            else:
                if interval[0] < kept[1]:
                    count += 1
                    if interval[1] < kept[1]:
                        kept = interval
                    else:
                        kept = kept
                else:
                    kept = interval

        return count
