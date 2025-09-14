# Create an empty dictionary. Allow 4 friends to enter their favorite language as value and use key as their names. Assume that the names are unique.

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
# Enter friends name: Gouhar
# Enter Language name: c
# Enter friends name: Harry
# Enter Language name: py
# Enter friends name: Rohan
# Enter Language name: jdk
# Enter friends name: John
# Enter Language name: cpp
# {'Gouhar': 'c', 'Harry': 'py', 'Rohan': 'jdk', 'John': 'cpp'}














