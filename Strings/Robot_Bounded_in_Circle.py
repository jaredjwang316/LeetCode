"""
Problem Description:
    - On an infinite plane, a robot initially stands at (0, 0) and faces north. Note that:
        * The north direction is the positive direction of the y-axis.
        * The south direction is the negative direction of the y-axis.
        * The east direction is the positive direction of the x-axis.
        * The west direction is the negative direction of the x-axis.

    - The robot can receive one of three instructions:
        * "G": go straight 1 unit.
        * "L": turn 90 degrees to the left (i.e., anti-clockwise direction).
        * "R": turn 90 degrees to the right (i.e., clockwise direction).

    - The robot performs the instructions given in order, and repeats them forever.
    - Return true if and only if there exists a circle in the plane such that the robot never 
    leaves the circle.

Constraints:
    - 1 <= instructions.length <= 100
    - instructions[i] is 'G', 'L' or, 'R'.
"""

def isRobotBounded(instructions):
    """
    :type instructions: str
    :rtype: bool
    """
    # robot initially stands at the origin (0, 0)
    robot_x = 0 #stores the x-coordinate of the robot's current position
    robot_y = 0 #stores the y-coordinate of the robot's current position

    # robot initially faces north
    robot_direction = "north"

    for instruction in instructions:
        if instruction == "L":  # robot turns 90 degrees counterclockwise
            if robot_direction == "north":
                robot_direction = "west"
            elif robot_direction == "west":
                robot_direction = "south" 
            elif robot_direction == "south":
                robot_direction = "east"
            elif robot_direction == "east":
                robot_direction = "north"
        elif instruction == "R":    # robot turns 90 degrees clockwise
            if robot_direction == "north":
                robot_direction = "east"
            elif robot_direction == "east":
                robot_direction = "south" 
            elif robot_direction == "south":
                robot_direction = "west"
            elif robot_direction == "west":
                robot_direction = "north"
        elif instruction == "G":    # robot goes straight 1 unit
            if robot_direction == "north":
                robot_x += 1
            elif robot_direction == "west":
                robot_y -= 1
            elif robot_direction == "south":
                robot_x -= 1
            elif robot_direction == "east":
                robot_y += 1
    
    # If the robot returns to the origin after one cycle, its movement is bounded and will repeat the same path
    if robot_x == 0 and robot_y == 0:
        return True

    # If the robot is not facing north, its direction will change after each cycle, causing its movements to eventually cancel out and return it to the origin
    if robot_direction != "north":
        return True
    
    return False

instructions = "GGLLGG"
# The robot is initially at (0, 0) facing the north direction.
# "G": move one step. Position: (0, 1). Direction: North.
# "G": move one step. Position: (0, 2). Direction: North.
# "L": turn 90 degrees anti-clockwise. Position: (0, 2). Direction: West.
# "L": turn 90 degrees anti-clockwise. Position: (0, 2). Direction: South.
# "G": move one step. Position: (0, 1). Direction: South.
# "G": move one step. Position: (0, 0). Direction: South.
# Repeating the instructions, the robot goes into the cycle: (0, 0) --> (0, 1) --> (0, 2) --> (0, 1) --> (0, 0).
# Based on that, we return true.
print(isRobotBounded(instructions)) #Output: True

instructions2 = "GG"
# The robot is initially at (0, 0) facing the north direction.
# "G": move one step. Position: (0, 1). Direction: North.
# "G": move one step. Position: (0, 2). Direction: North.
# Repeating the instructions, keeps advancing in the north direction and does not go into cycles.
# Based on that, we return false.
print(isRobotBounded(instructions2))    #Output: False

instructions3 = "GL"
# The robot is initially at (0, 0) facing the north direction.
# "G": move one step. Position: (0, 1). Direction: North.
# "L": turn 90 degrees anti-clockwise. Position: (0, 1). Direction: West.
# "G": move one step. Position: (-1, 1). Direction: West.
# "L": turn 90 degrees anti-clockwise. Position: (-1, 1). Direction: South.
# "G": move one step. Position: (-1, 0). Direction: South.
# "L": turn 90 degrees anti-clockwise. Position: (-1, 0). Direction: East.
# "G": move one step. Position: (0, 0). Direction: East.
# "L": turn 90 degrees anti-clockwise. Position: (0, 0). Direction: North.
# Repeating the instructions, the robot goes into the cycle: (0, 0) --> (0, 1) --> (-1, 1) --> (-1, 0) --> (0, 0).
# Based on that, we return true.
print(isRobotBounded(instructions3))    #Output: True