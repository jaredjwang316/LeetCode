"""
Problem Description:
    - You are given a string s consisting of lowercase English letters.
    - The score of a string is the sum of the positions of its characters in the alphabet, 
    where 'a' = 1, 'b' = 2, ..., 'z' = 26.
    - Determine whether there exists an index i such that the string can be split into two 
    non-empty substrings s[0..i] and s[(i + 1)..(n - 1)] that have equal scores.
    - Return true if such a split exists, otherwise return false.

Constraints:
    - 2 <= s.length <= 100
    - s consists of lowercase English letters.
"""

def scoreBalance(s):
    """
    :type s: str
    :rtype: bool
    """
    left_score = 0
    for i in range(len(s)):
        left_score = left_score + (ord(s[i]) - 97 + 1)  #the ascii value for lowercase 'a' is 97
    
    right_score = 0
    for i in range(len(s) - 1, 0, -1):  #split into two non-empty substrings
        right_score = right_score + (ord(s[i]) - 97 + 1)
        left_score = left_score - (ord(s[i]) - 97 + 1)

        if right_score == left_score:
            return True
    
    return False

s = "adcb"
print(scoreBalance(s))  #Output: True

s2 = "bace"
print(scoreBalance(s2)) #Output: False