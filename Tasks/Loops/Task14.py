    #Task14: Ask user for total students in class, take input for marks for all students
    # output the average, heighest and lowest marks


# Task 14: Calculate average, highest, and lowest marks

# Ask user for total number of students
total_students = int(input("Enter the total number of students: "))

# Initialize list to store marks
marks = []

# Take marks input for each student
for i in range(total_students):
    mark = float(input(f"Enter marks for student {i+1}: "))
    marks.append(mark)

# Calculate average, highest, and lowest
average = sum(marks) / total_students
highest = max(marks)
lowest = min(marks)

# Output the results
print(f"\nAverage marks: {average:.2f}")
print(f"Highest marks: {highest}")
print(f"Lowest marks: {lowest}")