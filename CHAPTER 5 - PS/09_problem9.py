# Can you change the value inside a list which contained in set S ?
# s = {8, 7, 12, "Harry", [1,2]}

s = {8, 7, 12, "Harry", [1,2]}

# Do chez hai
# Ek list ko set ke andr update nhi kr skte hai
# Agr kar bhi skte na to indexing krke change kr skte hai

# Output:-
# TypeError: unhashable type: 'list'

# Isko is trha likha ajye to change kr skte hai
s = {8, 7, 12, "Harry", (1,2)}

