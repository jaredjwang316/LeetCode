"""
Problem Description:
    - You are given a string s consisting only of characters 'a' and 'b'.
    - You can delete any number of characters in s to make s balanced. s is balanced if 
    there is no pair of indices (i,j) such that i < j and s[i] = 'b' and s[j]= 'a'.
    - Return the minimum number of deletions needed to make s balanced.

Constraints:
    - 1 <= s.length <= 10^5
    - s[i] is 'a' or 'b'.
"""

def minimumDeletions(s):
    """
    :type s: str
    :rtype: int
    """
    deletion_cost = 0

    #Baseline: assume that the optimal approach is to delete all a's
    for ch in s:
        if ch == 'a':
            deletion_cost += 1
    
    best_cost = deletion_cost

    # shift the boundary that separates 'a' and 'b' from left to right
    for ch in s:
        if ch == 'a':   # Since this character has already been processed, it is considered to the left of the boundary, thus can be preserved
            deletion_cost -= 1
        else:   # Since this character has already been processed, it is considered to the left of the boundary, thus needs to be deleted
            deletion_cost += 1
        
        best_cost = min(best_cost, deletion_cost)
    
    return best_cost

s = "aababbab"
print(minimumDeletions(s))  #Output: 2

s2 = "bbaaaaabb"
print(minimumDeletions(s2)) #Output: 2 because the only solution is to delete the first two characters.