"""
Problem Description:
    - Given an n x n array of integers matrix, return the minimum sum of any falling path through matrix.
    - A falling path starts at any element in the first row and chooses the element in the next row that 
    is either directly below or diagonally left/right. Specifically, the next element from position 
    (row, col) will be (row + 1, col - 1), (row + 1, col), or (row + 1, col + 1).

Constraints:
    - n == matrix.length == matrix[i].length
    - 1 <= n <= 100
    - -100 <= matrix[i][j] <= 100
"""

def minFallingPathSum(matrix):
    """
    :type matrix: List[List[int]]
    :rtype: int
    """
    for r in range(1, len(matrix)):
        for c in range(len(matrix[r])):
            # Consider matrix boundaries
            if c == 0:
                # Can come from directly above (same column) or diagonally upper-right (corresponds to diagonally left movement in the problem description)
                matrix[r][c] += min(matrix[r - 1][c], matrix[r - 1][c + 1])
            elif c == len(matrix[r]) - 1:
                # Can come from directly above (same column) or diagonally upper-left (corresponds to diagonally right movement in the problem description)
                matrix[r][c] += min(matrix[r - 1][c - 1], matrix[r - 1][c])
            else:
                # Can come from directly above (same column), diagonally upper-left (corresponds to diagonally right movement in the problem description), or diagonally upper-right (corresponds to diagonally left movement in the problem description)
                matrix[r][c] += min(matrix[r - 1][c - 1], matrix[r - 1][c], matrix[r - 1][c + 1])
    
    return min(matrix[-1])

matrix = [[2,1,3],[6,5,4],[7,8,9]]
print(minFallingPathSum(matrix))    #Output: 13.  Possible falling paths are 1 -> 5 -> 7 or 1 -> 4 -> 8.

matrix2 = [[-19,57],[-40,-5]]
print(minFallingPathSum(matrix2))   #Output: -59.  The minimum falling path is -19 -> -40.

