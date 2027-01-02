"""
Problem Description:
    - You have intercepted a secret message encoded as a string of numbers. The message is decoded via 
    the following mapping:
        "1" -> 'A'
        "2" -> 'B'
        ...
        "25" -> 'Y'
        "26" -> 'Z'

    - However, while decoding the message, you realize that there are many different ways you can decode 
    the message because some codes are contained in other codes ("2" and "5" vs "25").

    For example, "11106" can be decoded into:
        * "AAJF" with the grouping (1, 1, 10, 6)
        * "KJF" with the grouping (11, 10, 6)
        * The grouping (1, 11, 06) is invalid because "06" is not a valid code (only "6" is valid).

    - Note: there may be strings that are impossible to decode.
    - Given a string s containing only digits, return the number of ways to decode it. If the entire 
    string cannot be decoded in any valid way, return 0.
    - The test cases are generated so that the answer fits in a 32-bit integer.

Constraints:
    - 1 <= s.length <= 100
    - s contains only digits and may contain leading zero(s).
"""

def numDecodings(s):
    """
    :type s: str
    :rtype: int
    """
    # If the first character is '0', there is no valid way to decode the string, as zero cannot be decoded by itself.
    if s[0] == "0": 
        return 0

    # dp[i] represents the number of valid ways to decode the first i characters of s, with dp[0] representing an empty string.
    dp = []

    # Initialize every DP position to 0 because we have not calculated the number of decoding possibilities for any prefix yet.
    for i in range(len(s) + 1):
        dp.append(0)
    
    # There is exactly ONE way to decode an empty string: decode nothing.
    dp[0] = 1

    for i in range(1, len(dp)):
        if i >= 2:
            # Extract the two characters immediately before position i.
            # Check whether these two digits form a valid decoding number (10-26).
            #
            # dp[i - 2] counts all valid ways to decode the characters
            # BEFORE these last two digits.
            # 
            # Add dp[i - 2] because every valid decoding of that earlier
            # prefix can be extended by decoding the last two digits together.
            if s[i - 2: i] >= "10" and s[i - 2: i] <= "26":
                dp[i] = dp[i] + dp[i - 2]
        
        # A single digit is valid only if it is not '0' (valid range: 1-9).
        if s[i - 1] != "0":
            # If the last digit is valid by itself, we can decode it as ONE letter.
            #
            # dp[i - 1] counts all valid ways to decode the characters
            # BEFORE the last digit.
            #
            # Add dp[i - 1] because every valid decoding of that earlier
            # prefix can be extended by decoding the last digit independently.
            dp[i] += dp[i - 1]

    return dp[-1]

s = "12"
print(numDecodings(s))  #Output: 2, as "12" could be decoded as "AB" (1 2) or "L" (12).

s2 = "226"
print(numDecodings(s2)) #Output: 3, as "226" could be decoded as "BZ" (2 26), "VF" (22 6), or "BBF" (2 2 6).

s3 = "06"
print(numDecodings(s3)) #Output: 0, as "06" cannot be mapped to "F" because of the leading zero ("6" is different from "06"). In this case, the string is not a valid encoding, so return 0.

s4 = "1201234"
print(numDecodings(s4)) #Output; 3