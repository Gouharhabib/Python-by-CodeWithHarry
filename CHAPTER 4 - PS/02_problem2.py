# Q: Write a program to accept marks of 6 students and display them in a soterd manner.

marks = []
# int likhna zaruri hai kyuki integer number hai string hota to int ka zarurt nhi hota..........
f1 = int(input("Enter marks here: "))
marks.append(f1)

f2 = int(input("Enter marks here: "))
marks.append(f2)

f3 = int(input("Enter marks here: "))
marks.append(f3)

f4 = int(input("Enter marks here: "))
marks.append(f4)

f5 = int(input("Enter marks here: "))
marks.append(f5)

f6 = int(input("Enter marks here: "))
marks.append(f6)

marks.sort() # Arrange in assending order number

print(marks)