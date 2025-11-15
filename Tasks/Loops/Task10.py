# Task10: use the loop to print a formatted multiplication table from 1 to 10
# for a value input
# 1 x 5 = 5
# 2 x 5 = 10

userInput = int(input("Enter a number: "))

for i in range(1, userInput+1):
    print(i, "X", userInput ,"=", i*userInput)
