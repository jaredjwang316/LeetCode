"""
Problem Description:
    - You are given a string s consisting of lowercase English letters, and an integer k.
    - Your task is to delete some (possibly none) of the characters in the string so that the number 
    of distinct characters in the resulting string is at most k.
    - Return the minimum number of deletions required to achieve this.

Constraints:
    - 1 <= s.length <= 16
    - 1 <= k <= 16
    - s consists only of lowercase English letters.
"""

from collections import Counter

def minDeletion(s, k):
    """
    :type s: str
    :type k: int
    :rtype: int
    """
    char_freq = Counter(s)

    # sort the dictionary based on the frequency of the characters in the string
    frequency_sorted = sorted(char_freq.items(), key = lambda x: x[1])

    answer = 0
    # If there are more than k distinct characters, delete the least frequently occurring characters
    # until only k distinct characters remain, minimizing the total number of deletions.
    for i in range(len(frequency_sorted) - k):
        answer += frequency_sorted[i][1]
    
    return answer

s = "abc"
k = 2
print(minDeletion(s, k))    #Output: 1

s2 = "aabb"
k2 = 2
print(minDeletion(s2, k2))  #Output: 0

s3 = "yyyzz"
k3 = 1
print(minDeletion(s3, k3))  #Output: 2