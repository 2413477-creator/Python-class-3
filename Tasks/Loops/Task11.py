# Task 11: Print a staircase of # of the size defined throught input
# example: 4
#
##
###
####

userInput = int(input("Enter a number: "))

for i in range(1, userInput):
    print("#"*i)