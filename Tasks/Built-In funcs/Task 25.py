# Task 25:  Take 2 inputs from the user and shuffle them into one
#  Exapmple: 1: Computer 2: Zain
# output: czoamipnuter


word1 = input("Enter first word: ")
word2 = input("Enter second word: ")

if len(word1) > len(word2):
    x = len(word1)
else:
    x = len(word2)

for i in range(x):
    i