# Task 12: Print a reverse staircase of # of the size defined throught input
# Example: 4
####
###
##
#



userInput = int(input("Enter a number: "))

for i in range(1, userInput):
    print("#"*((userInput+1)-i))
print("#")