# If the names of 2 friends are same, what will happen to the program in problem 6 ?

d = {}

name = input("Enter friends name: ")
lang = input("Enter Language name: ")
d.update({name: lang})

name = input("Enter friends name: ")
lang = input("Enter Language name: ")
d.update({name: lang})

name = input("Enter friends name: ")
lang = input("Enter Language name: ")
d.update({name: lang})

name = input("Enter friends name: ")
lang = input("Enter Language name: ")
d.update({name: lang})

print(d)

# Output:-
# Enter friends name: gouhar
# Enter Language name: py
# Enter friends name: harry
# Enter Language name: py
# Enter friends name: rohan
# Enter Language name: js
# Enter friends name: rohan
# Enter Language name: c
# {'gouhar': 'py', 'harry': 'py', 'rohan': 'c'}

# rohan ka languge update ho gya js se c (d.update({name: lang}))






