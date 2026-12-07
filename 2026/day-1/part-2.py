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

# Dictionary of the three smallest key-value pairs (smallest by value)
threeSmallestIds = {}

# Make a while loop that repeats until the three smallest dictionary is filled
while len(threeSmallestIds) < 3:
    # Get the current min from the ID table
    currentMin = min(idTable, key=idTable.get)
    # Put the min in the threeLargestIds dictionary
    threeSmallestIds[currentMin] = idTable.get(currentMin)
    # Remove the current min from the idTable
    idTable.pop(currentMin)

# Here are the three smallest values and their keys
print(threeSmallestIds)

# Grab just the keys out of the three smallest key-value pairs
theBiggestTheLargest = threeSmallestIds.keys()
# Loop through the smallest keys and multiply them
totalSum = 1
for key in theBiggestTheLargest:
    totalSum *= key

# Print the final, summed answer
print("Total Sum:", totalSum)





