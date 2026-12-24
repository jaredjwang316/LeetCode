"""
Problem Description:
    - Given a string s, calculate its reverse degree.
    - The reverse degree is calculated as follows:
        * For each character, multiply its position in the reversed alphabet 
        ('a' = 26, 'b' = 25, ..., 'z' = 1) with its position in the string (1-indexed).
        * Sum these products for all characters in the string.
    - Return the reverse degree of s.

Constraints:
    - 1 <= s.length <= 1000
    - s contains only lowercase English letters.
"""

def reverseDegree(s):
    """
    :type s: str
    :rtype: int
    """
    reverse_degree = 0

    for i,ch in enumerate(s):
        # ord(a) = 97 which maps to 26, ord(b) = 98 which maps to 27, ...
        # with this rule, we can observe that the index in reversed alphabet = -(ord(current character)) + 123
        reverse_degree = reverse_degree + (i + 1) * (123 - ord(ch))
    
    return reverse_degree

s = "abc"
print(reverseDegree(s)) #Output: 148, because 26 + 50 + 72 = 148.

s2 = "zaza"
print(reverseDegree(s2))    #Output: 160, because 1 + 52 + 3 + 104 = 160.