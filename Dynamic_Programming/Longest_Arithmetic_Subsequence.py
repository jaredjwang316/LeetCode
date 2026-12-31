"""
Problem Description:
    - Given an array nums of integers, return the length of the longest arithmetic subsequence in nums.
    - Note that:
        * A subsequence is an array that can be derived from another array by deleting some or no 
        elements without changing the order of the remaining elements.
        * A sequence seq is arithmetic if seq[i + 1] - seq[i] are all the same value 
        (for 0 <= i < seq.length - 1).

Constraints:
    - 2 <= nums.length <= 1500
    - 0 <= nums[i] <= 500
"""

def longestArithSeqLength(nums):
    """
    :type nums: List[int]
    :rtype: int
    """

    arithmetic_dp = []

    for i in range(len(nums)):
        # Each dictionary stores arithmetic subsequences that END at that index.
        #
        # Key: The common arithmetic difference between consecutive elements.
        # Value: The length of the longest arithmetic subsequence ending
        #        at this index with that particular difference.
        arithmetic_dp.append({})
    
    # The minimum length of an arithmetic subsequence is 2,
    # since at least 2 elements are needed to establish a difference.
    best_len = 2

    #The nested loop considers every possible predecessor j before the current index i. For each difference, we either establish a new 
    # arithmetic subsequence of length 2 or extend an existing subsequence by 1.  This allows us to maintain the longest arithmetic 
    # subsequence ending at each index for each particular difference.
    for i in range(1, len(nums)):
        for j in range(i):
            if nums[i] - nums[j] not in arithmetic_dp[j]:
                # If this difference does not exist in the dictionary at index j,
                # there is no previously recorded subsequence ending at j
                # that we can extend with this difference.
                #
                # Therefore, start a new arithmetic subsequence using
                # nums[j] and nums[i], which has a length of 2.
                (arithmetic_dp[i])[ nums[i] - nums[j] ] = 2
            else:
                # If this difference already exists in the dictionary at index j,
                # we can extend the previously found arithmetic subsequence
                # ending at j by adding nums[i].
                #
                # Increase its length by 1 and store the new length
                # in the dictionary at index i.
                (arithmetic_dp[i])[ nums[i] - nums[j] ] = (arithmetic_dp[j])[ nums[i] - nums[j] ] + 1
            
            best_len = max(best_len, (arithmetic_dp[i])[ nums[i] - nums[j] ])

    return best_len

nums = [3, 6, 9, 12]
print(longestArithSeqLength(nums))  #Output: 4

nums2 = [9, 4, 7, 2, 10]
# The longest arithmetic subsequence is [4, 7, 10] (indices 1, 2, 4), with a common difference of 3. 
# There is no arithmetic subsequence of length 4.
print(longestArithSeqLength(nums2)) #Output: 3

nums3 = [20, 1, 15, 3, 10, 5, 8]
#  The longest arithmetic subsequence is [20, 15, 10, 5] (indices 0, 2, 4, 5), with a common difference of -5.
print(longestArithSeqLength(nums3)) #Output: 4

nums4 = [15,360,342,75,267,113,272,344,95,348,35,475,95,7,274,413,493,316,348,97,281,381,497,125,58,66,321,162,427,146,453,23,24,383,340,478,258,94,336,373,479,225,69,62,293,81,252,465,284,152,268,327]
print(longestArithSeqLength(nums4)) #Output: 3