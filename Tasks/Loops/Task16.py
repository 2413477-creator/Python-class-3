# Task 16: Output fish of the size defined through input of the symbol defined through input 
# example: size = 4, symbol = '#'
   #
  ###
 #####
#######
 #####
  ###
   #
  ###
 #####
#######    

# Task 16: Output fish of given size using given symbol

# Take input for size and symbol
size = int(input("Enter the size of the fish: "))
symbol = input("Enter the symbol to use: ")

# Upper part of the fish (including middle)
for i in range(size):
    spaces = " " * (size - i - 1)
    symbols = symbol * (2 * i + 1)
    print(spaces + symbols)

# Lower part of the fish (mirror of upper part, excluding middle row)
for i in range(size - 1, -1, -1):
    spaces = " " * (size - i - 1)
    symbols = symbol * (2 * i + 1)
    print(spaces + symbols)