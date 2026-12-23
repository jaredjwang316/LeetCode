"""
Problem Description:
    - A binary string is monotone increasing if it consists of some number of 0's (possibly none), 
    followed by some number of 1's (also possibly none).
    - You are given a binary string s. You can flip s[i] changing it from 0 to 1 or from 1 to 0.
    - Return the minimum number of flips to make s monotone increasing.

Constraints:
    - 1 <= s.length <= 10^5
    - s[i] is either '0' or '1'.
"""

def minFlipsMonoIncr(s):
    """
    :type s: str
    :rtype: int
    """
    
    flip_cost = 0
    for ch in s:
        if ch == "0":
            flip_cost += 1

    #Define baseline case where we need to flip all 0s to 1s, assuming this is the minimum cost.
    best_cost = flip_cost

    # creating a boundary from left to right
    for ch in s:
        if ch == "0":
            # Since this character has been processed, it is now considered to the left of the boundary, so this zero no longer needs to be flipped
            flip_cost -= 1
        else:
            # Since this character has already been processed, it is now considered to the left of the boundary, thus it needs to be flipped to zero
            flip_cost += 1
        
        best_cost = min(best_cost, flip_cost)
    
    return best_cost

s = "00110"
print(minFlipsMonoIncr(s))  #Output: 1 as we flip the last digit to get 00111.

s2 = "010110"
print(minFlipsMonoIncr(s2)) #Output: 2 because we flip to get 011111, or alternatively 000111.

s3 = "00011000"
print(minFlipsMonoIncr(s3)) #Output: 2 because we flip to get 00000000.

