# import os
# cwd = os.getcwd()  # Get the current working directory (cwd)
# files = os.listdir(cwd)  # Get all the files in that directory
# print("Files in %r: %s" % (cwd, files))

finalPositions = list()
inputs = list()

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
        currentIndex -= rotateAmount
        # Use modulo to get rid of unnecessary 100s (full turns)
        currentIndex %= 100
        # Find the absolute value to get the final index of this iteration
        abs(currentIndex)

        finalPositions.append(currentIndex)
        # Testing to see results in console
        # print("3) Final Index:", currentIndex)

    # This defines right (positive) rotations
    elif inputs[i][0] == "R":
        # Add the rotation amount (modulo 100 to get rid of a whole turn)
        currentIndex += (rotateAmount % 100)
        # If final answer is over 99, subtract 100
        if currentIndex > 99:
            currentIndex -= 100
        
        finalPositions.append(currentIndex)
        # Testing to see results in console
        # print("3) Final Index:", currentIndex)


# Finally use a for loop to count the amount of final 0's
counter = 0
for i in range(len(finalPositions)):
    if finalPositions[i] == 0:
        counter += 1

print("This many zeroes:", counter)