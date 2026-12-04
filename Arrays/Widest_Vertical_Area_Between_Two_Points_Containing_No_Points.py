"""
Problem Description:
    - Given n points on a 2D plane where points[i] = [xi, yi], Return the widest vertical area between 
    two points such that no points are inside the area.
    - A vertical area is an area of fixed-width extending infinitely along the y-axis (i.e., infinite 
    height). The widest vertical area is the one with the maximum width.
    - Note that points on the edge of a vertical area are not considered included in the area.

Constraints:
    - n == points.length
    - 2 <= n <= 10^5
    - points[i].length == 2
    - 0 <= xi, yi <= 10^9
"""

def maxWidthOfVerticalArea(points):
    """
    :type points: List[List[int]]
    :rtype: int
    """
    maxVerticalWidth = 0

    #sort the points based on their x-coordinate to help find the widest vertical area between two points such that no points lie inside the area
    points.sort(key = lambda x: x[0])

    for i in range(1, len(points)):
        maxVerticalWidth = max(maxVerticalWidth, points[i][0] - points[i - 1][0])
    
    return maxVerticalWidth

points = [[8,7],[9,9],[7,4],[9,7]]
print(maxWidthOfVerticalArea(points))   #Output: 1

points2 = [[3,1],[9,0],[1,0],[1,4],[5,3],[8,8]]
print(maxWidthOfVerticalArea(points2))  #Output: 3