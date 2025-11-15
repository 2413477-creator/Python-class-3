# TASK #2: Take your sibling's age as input and output
# how old they will be when u turn 50

userAge = int(input("Enter your age : "))
sibAge = int(input("Enter sibling's age : "))

ageDiff = userAge - sibAge         # difference between you and your sibling

print("Your sibling will be", 50 - ageDiff , "when you are 50.")