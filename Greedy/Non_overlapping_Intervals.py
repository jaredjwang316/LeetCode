"""
Problem Description:
    - Given an array of intervals intervals where intervals[i] = [starti, endi], return the minimum 
    number of intervals you need to remove to make the rest of the intervals non-overlapping.

    - Note that intervals which only touch at a point are non-overlapping. For example, [1, 2] and 
    [2, 3] are non-overlapping.

Constraints:
    - 1 <= intervals.length <= 10^5
    - intervals[i].length == 2
    - -5 * 10^4 <= starti < endi <= 5 * 10^4
"""

def eraseOverlapIntervals(intervals):
    """
    :type intervals: List[List[int]]
    :rtype: int
    """

    # Sort intervals by their ending points in ascending order.
    # Greedily prioritize intervals that end earliest because they
    # leave the most remaining space for subsequent intervals,
    # allowing us to keep as many non-overlapping intervals as possible.
    intervals.sort(key = lambda x: x[1])
    
    count_removals = 0

    # Stores the ending point of the most recently selected (kept) interval
    prev_end = intervals[0][1]

    for i in range(1, len(intervals)):
        #Note: intervals which only touch at a point are non-overlapping.

        # If the current interval starts before the previous
        # selected interval ends, the two intervals overlap.
        if intervals[i][0] < prev_end:
            count_removals += 1
        else:
            # No overlap: keep the current interval and update
            # prev_end to its ending point.
            prev_end = intervals[i][1]
    
    return count_removals

intervals = [[1,2],[2,3],[3,4],[1,3]]
print(eraseOverlapIntervals(intervals)) # Output: 1. [1,3] can be removed and the rest of the intervals are non-overlapping.

intervals2 = [[1,2],[1,2],[1,2]]
print(eraseOverlapIntervals(intervals2))    #Output: 2.  You need to remove two [1,2] to make the rest of the intervals non-overlapping.

intervals3 = [[1,2],[2,3]]
print(eraseOverlapIntervals(intervals3))    #Output: 0