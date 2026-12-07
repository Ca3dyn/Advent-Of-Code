inputs = list()

# Open the inputs from the txt file and put into a list
# I dont love using an absolute path but whatever
with open('/Users/ca3dyn/Desktop/VSCode/advent_of_code/2026/day-1/inputs.txt', 'r') as inputFile:
    # Reading each line independently, stripping them of newlines, and adding to inputs
    line = inputFile.readline()
    while line:
        inputs.append(line.strip())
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

for i in range(10):


# running into an issue where i can store the ids in key-value pairs but I am unsure
# on how I am going to go through the dictionary to find which key has the largest value
# perhaps another data structure should be used?