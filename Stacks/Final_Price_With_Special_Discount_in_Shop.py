"""
Problem Description:
    You are given an integer array prices where prices[i] is the price of the ith item in a shop.

    There is a special discount for items in the shop. If you buy the ith item, then you will receive 
    a discount equivalent to prices[j] where j is the minimum index such that j > i and 
    prices[j] <= prices[i]. Otherwise, you will not receive any discount at all.

    Return an integer array answer where answer[i] is the final price you will pay for the ith item 
    of the shop, considering the special discount.

Constraints:
    1 <= prices.length <= 500
    1 <= prices[i] <= 10^3
 
"""

def finalPrices(prices):
    """
    :type prices: List[int]
    :rtype: List[int]
    """
    # The stack stores indices of previously encountered items that have not yet found their next cheaper or equal price.
    index_stack = []

    # The algorithm maintains strictly increasing prices in the stack because it processes
    # every price greater than or equal to the current price, applies the discount, and pops its index
    # before appending the current index.
    for p, price in enumerate(prices):
        # Check whether the current price is less than or equal to the price at the index on top of the stack.
        # If it is, we have found the next available discount for that previous item.
        # Continue popping because the current price might also be the next discount for other indices underneath the top.
        while(len(index_stack) > 0 and price <= prices[index_stack[-1]]):
            temp = index_stack.pop()
            prices[temp] = prices[temp] - price

        # Push the current item's index onto the stack because we have not yet found a future price that is cheaper
        # than or equal to its original price.
        index_stack.append(p)

    return prices 

print(finalPrices([8,4,6,2,3])) #[4,2,4,2,3]

print(finalPrices([1,2,3,4,5])) #[1,2,3,4,5]

print(finalPrices([10,1,1,6])) #[9,0,1,6]