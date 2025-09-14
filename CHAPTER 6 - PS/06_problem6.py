# Write a program to calculate the grade of a student from his marks from the following scheme:
# 90 - 100 => O
# 80 - 90 => E
# 70 - 80 => A 
# 60 - 70 => B 
# 50 - 40 => C 
# < 40 => F


marks = int(input("Enter your marks: "))

if(marks <= 100 and marks >= 90):
    grade = "O" 
elif(marks <= 90 and marks >= 80):
    grade = "E"
elif(marks <= 80 and marks >= 70):
    grade = "A"
elif(marks <= 70 and marks >= 60):
    grade = "B"
elif(marks <= 60 and marks >= 50):
    grade = "C"
elif(marks <= 50 and marks >= 40):
    grade = "D"
elif(marks < 40):
    grade = "F"

print("Your grade is: ",grade)
