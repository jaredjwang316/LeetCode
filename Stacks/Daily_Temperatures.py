"""
Problem Description:
    - Given an array of integers temperatures represents the daily temperatures, return an array 
    answer such that answer[i] is the number of days you have to wait after the ith day to get a 
    warmer temperature. If there is no future day for which this is possible, keep 
    answer[i] == 0 instead.

Constraints:
    - 1 <= temperatures.length <= 10^5
    - 30 <= temperatures[i] <= 100
"""

def dailyTemperatures(temperatures):
    """
    :type temperatures: List[int]
    :rtype: List[int]
    """
    answer = []
    for i in range(len(temperatures)):
        # if there is no future warmer temperatures, then answer[i] = 0
        answer.append(0)

    # The stack stores indices of previously encountered days that have not yet encountered a warmer temperature.
    theStack = []

    # The algorithm maintains the non-increasing order of temperatures in the stack because it removes every
    # temperature smaller than the current temperature before appending the current index.
    for i, temperature in enumerate(temperatures):
        # Check whether the current temperature is warmer than
        # the temperature at the index on top of the stack.
        #
        # If it is warmer, we have found the next warmer day
        # for that previous index.
        #
        # Continue popping because the current temperature
        # might also be the next warmer day for other indices
        # underneath the top of the stack.
        while (len(theStack) > 0 and temperature > temperatures[theStack[-1]]):
            temp = theStack.pop()   #store the previous day whose next warmer temperature has been found

            # Calculate how many days we waited until we found a warmer temperature.
            # Current day index - previous day index
            answer[temp] = i - temp

        # Push the current day's index onto the stack because
        # we have not yet found a future warmer temperature for it.
        theStack.append(i)
    return answer

temperatures = [73,74,75,71,69,72,76,73]
print(dailyTemperatures(temperatures))  #Output: [1,1,4,2,1,1,0,0]

temperatures2 = [30,40,50,60]
print(dailyTemperatures(temperatures2)) #Output: [1,1,1,0]

temperatures3 = [30,60,90]
print(dailyTemperatures(temperatures3)) #Output: [1,1,0]

temperatures4 = [75, 75, 70]
print(dailyTemperatures(temperatures4)) #Output: [0,0,0]

temperatures5 = [75, 75, 76]
print(dailyTemperatures(temperatures5)) #Output: [2,1,0]

temperatures6 = [77, 77, 77]
print(dailyTemperatures(temperatures6)) #Output: [0,0,0]