#Task 22: take an input from the user and output strings of increaing size starting from 1
# example: Computer
# Output: C Co Com Comp Compu ... Computer

userInput = input("Enter a word")

for i in len(userInput):
    print(userInput[:i])