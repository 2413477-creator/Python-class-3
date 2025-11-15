# Task 15: output a pyramid of size defined through input of the symbol defined through input
# example: 5
   #  
  ###
 #####
#######

# Take input for size and symbol
size = int(input("Enter the size of the fish: "))
symbol = '#'

for i in range(size):
    spaces = " " * (size - i - 1)
    symbols = symbol * (2 * i + 1)
    print(spaces + symbols)
