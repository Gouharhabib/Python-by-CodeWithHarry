# Write a program to find out wheather a student has passed or failed
# if it requires a total of 40% and at leat 33% in each subject to pass. 
# Assume 3 subject and take marks as an input from the user.

marks1 = int(input("Enter marks 1: "))
marks2 = int(input("Enter marks 2: "))
marks3 = int(input("Enter marks 3: "))

# Checking for total percent
total_percent = ((marks1 + marks2 + marks3)/300)*100

if(total_percent >= 40 and marks1>=33 and marks3>=33 and marks3>=33):
    print("Hurray!! You are pass:",total_percent)

else:
    print("You failed, Try again:",total_percent)



