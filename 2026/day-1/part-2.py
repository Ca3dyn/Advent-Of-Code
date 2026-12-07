inputs = list()

# Open the inputs from the txt file and put into a list
# I dont love using an absolute path but whatever
with open('/Users/ca3dyn/Desktop/VSCode/advent_of_code/2026/day-1/inputs.txt', 'r') as inputFile:
    # Reading each line independently, stripping them of newlines, and adding to inputs
    line = inputFile.readline()
    while line:
        inputs.append(int(line.strip()))
        line = inputFile.readline()


# Create a hash table to store the ids as keys and the
# number of times they appear as the key's values
idTable = {}
for id in inputs:
    # If the id exists in the table
    if id in idTable:
        idTable[id] += 1
    # The id does not yet exist in the table
    else:
        idTable[id] = 1

# Dictionary of the three largest key-value pairs (largest by value)
threeLargestIds = {}

# Make a while loop that repeats until the three largest dictionary is filled
while len(threeLargestIds) < 3:
    # Get the current max from the ID table
    currentMax = max(idTable, key=idTable.get)
    # Put the max in the threeLargestIds dictionary
    threeLargestIds[currentMax] = idTable.get(currentMax)
    # Remove the current max from the idTable
    idTable.pop(currentMax)

# Here are the three largest values and their keys
print(threeLargestIds)

# Grab just the keys out of the three largest key-value pairs
theBiggestTheLargest = threeLargestIds.keys()
# Loop through the largest keys and multiply them
totalSum = 1
for key in theBiggestTheLargest:
    totalSum *= key

# Print the final, summed answer
print("Total Sum:", totalSum)





