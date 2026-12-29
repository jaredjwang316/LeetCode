"""
Problem Description:
    - Given two strings word1 and word2, return the minimum number of operations required to 
    convert word1 to word2.
    - You have the following three operations permitted on a word:
        * Insert a character
        * Delete a character
        * Replace a character

Constraints:
    - 0 <= word1.length, word2.length <= 500
    - word1 and word2 consist of lowercase English letters.
"""

def minDistance(word1, word2):
    """
    :type word1: str
    :type word2: str
    :rtype: int
    """
    dp = []
    # Each row represents a prefix (first i characters) of word1.
    # Each column represents a prefix (first j characters) of word2.
    # The first row and column represent empty strings.
    # dp[i][j] stores the minimum number of operations needed to
    # convert the first i characters of word1 into the first j
    # characters of word2 using insertion, deletion, and replacement.
    for i in range(len(word1) + 1):
        subList = []
        for j in range(len(word2) + 1):
            subList.append(0)
        dp.append(subList)
    
    # it takes i number of deletions to convert the first i characters of word1 into an empty string
    for i in range(len(word1) + 1):
        dp[i][0] = i

    # it takes j number of insertions to convert an empty string to the first j characters of word2
    for j in range(len(word2) + 1):
        dp[0][j] = j

    for i in range(1, len(word1) + 1):
        for j in range(1, len(word2) + 1):
            if word1[i - 1] == word2[j - 1]:    #If characters match, then no additional operations needed
                # we can use the minimum edit distance from the previous prefixes of both strings.
                dp[i][j] = dp[i - 1][j - 1]
            else:
                # Since the current characters do not match, we must
                # consider the three possible operations.
                #
                # Think backwards: What smaller subproblem would we
                # need to solve BEFORE performing the final operation?
                #
                # dp[i - 1][j - 1]: REPLACE the last character of
                # word1 with the last character of word2, so both
                # prefixes become one character shorter.
                # What if both last characters had not been considered yet?
                #
                # dp[i][j - 1]: INSERT the last character of word2
                # into word1, so we consider one fewer character
                # in word2 while keeping word1's prefix unchanged.
                # What if the last character of word2 had not been inserted yet?
                #
                # dp[i - 1][j]: DELETE the last character of word1,
                # so we consider one fewer character in word1
                # while keeping word2's prefix unchanged.
                # What if the last character of word1 had not been deleted yet?
                #
                # Add 1 because whichever operation we choose
                # (insert, delete, or replace) costs one operation.
                # Take the minimum because we want the fewest operations.
                dp[i][j] = 1 + min(dp[i - 1][j - 1], dp[i][j - 1], dp[i - 1][j])

    return dp[-1][-1]

word1 = "horse"
word2 = "ros"
print(minDistance(word1, word2))    #Output: 3

word3 = "intention"
word4 = "execution"
print(minDistance(word3, word4))    #Output: 5