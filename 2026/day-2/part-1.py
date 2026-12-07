# Start day-2 part-1.
# First problem, figure out how to start at the first r
# Make a movement counter to track how far it moves using roygbv repeatedly.
# Make a string "roygbv" then multiply it as many times as there are characters in the input
#   then concatenate them all

inputs = list()
scaledPath = "roygbv"

# Open the inputs from the txt file and put into a list
# Opened from advent_of_code main path, so add in the proceeding file ladder
with open('inputs.txt', 'r') as inputFile:
    # Reading each line independently, stripping them of newlines, and adding to inputs
    line = inputFile.readline()
    while line:
        inputs.append(line.strip())
        line = inputFile.readline()

print(inputs)