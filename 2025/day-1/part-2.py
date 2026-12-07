# import os
# cwd = os.getcwd()  # Get the current working directory (cwd)
# files = os.listdir(cwd)  # Get all the files in that directory
# print("Files in %r: %s" % (cwd, files))

finalPositions = list()
inputs = list()
finalZeroes = 0
passingZeroes = 0
# The variable storing the amount of times the dial points at 0.
# Add (ending at zero) + (points at zero during the rotation)
totalZeroCount = 0

# Open the inputs from the txt file and put into a list
# I dont love using an absolute path but whatever
with open('/Users/ca3dyn/Desktop/VSCode/advent_of_code/2025/day-1/inputs.txt', 'r') as inputFile:
    # Reading each line independently, stripping them of newlines, and adding to inputs
    line = inputFile.readline()
    while line:
        inputs.append(line.strip())
        line = inputFile.readline()

# Starting lock index is always 50
currentIndex = 50

# Increment through every single input of rotations
for i in range(len(inputs)):

    # Set up fresh rotateAmount
    rotateAmount = ""

    # Grabbing number of rotations first
    for number in range(1, len(inputs[i])):
        rotateAmount += str(inputs[i][number])

    # Set rotateAmount to be an integer
    rotateAmount = int(rotateAmount)

    # Testing to see results in console
    # print()
    # print("Step:", i)
    # print("1) Current Index:", currentIndex)
    # print("2) Rotate Amount:", rotateAmount)

    # This defines left (negative) rotations
    if inputs[i][0] == "L":
        # Subtract the rotation amount
        rotateAmount = -rotateAmount
        currentIndex += rotateAmount

        # ERROR: the issue is that with negatives, when the last final position was 0,
        # it subtracts the next rotation from zero, but when it cancels them out
        # by adding the 100, it counts as going back over zero again

        # This is where we deal with <0 (passing zero)
        # NOTE: when using modulo with negative dividends, the output is whatever
        #   the multiple of the divisor is that is bigger than the absolute value of the
        #   dividend, subtracted by the dividend.
        #   Ex: -427 mod 100 = 73
        #   because the multiple we use is (5) * 100 = 500 then - 427 which equals 73
        while currentIndex < 0:
            currentIndex += 100
            if currentIndex != 0:
                passingZeroes += 1

        finalPositions.append(currentIndex)
        # Testing to see results in console
        # print("3) Final Index:", currentIndex)

    # This defines right (positive) rotations
    elif inputs[i][0] == "R":
        # Add the rotation amount
        currentIndex += rotateAmount

        # This is where we deal with >99 (passing zero)
        while currentIndex > 99:
            currentIndex -= 100
            if currentIndex != 0:
                passingZeroes += 1
        
        finalPositions.append(currentIndex)
        # Testing to see results in console
        # print("3) Final Index:", currentIndex)


# Finally use a for loop to count the amount of final zeroes
for i in range(len(finalPositions)):
    if finalPositions[i] == 0:
        finalZeroes += 1

totalZeroCount = finalZeroes + passingZeroes
print("Final Zeroes:", finalZeroes)
print("Passing Zeroes:", passingZeroes)
print("Total Zeroes:", totalZeroCount)