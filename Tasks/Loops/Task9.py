#Task 9: Ask user for a number and output each digit as a word
#limit: 3 digits only
#example 123
#Output = 1 2 3

userInput = input("Enter your number: ")
digits = []

print("User Input :", userInput) # outputting the userinput so he can see what he inserted

for i in range(len(userInput)):
    userInput = int(userInput)
    digit = userInput % 10 
    digits.append(digit)
    userInput = userInput // 10

def numToWord(d):
    if d == 1:
        return("One")
    elif d == 2: 
        return 'two'
    elif d == 3: 
        return 'three'
    elif d == 4: 
        return 'four'
    elif d == 5: 
        return 'five'
    elif d == 6: 
        return 'six'
    elif d == 7: 
        return 'seven'
    elif d == 8: 
        return 'eight'
    elif d == 9: 
        return 'nine'
    elif d == 0:
        return 'zero'


for i in digits:
    print(numToWord(i), end = " ") # fetched all words here

print()
digits.reverse()

for i in digits:
    print(numToWord(i), end = " ") # correct order output
