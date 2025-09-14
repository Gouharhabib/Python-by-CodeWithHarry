# 1. CONCATENATION: Tuples can be represented using '+' operator.
tuple1 = (1, 2, 3)
tuple2 = (4, 5, 6)

concatenated = tuple1 + tuple2
print(concatenated) # Output: (1, 2, 3, 4, 5, 6)

# 2. REPETITION: Tuples can be repeted using the '*' operator.
my_tuples = (1, 2, 3)
repeated = my_tuples * 3

print(repeated) # Output: (1, 2, 3, 1, 2, 3, 1, 2, 3)

# 3. MEMBERSHIP: You can check if an item exists in a tuple using the 'in' keyword.
our_tuple = (1, 2, 3)

print(2 in our_tuple) # Output: True
print(4 in our_tuple) # Output: False

# 4. LENGTH: Use the'len()' function to get the length of a tuple
m_tuple = (1, 2, 3, 4)
print(len(m_tuple)) # Output: 4

# 5. MIN and MAX: Use the 'min()' and 'max()' function to get the smallest and largest element in a tuple.
tup = (3, 2, 4, 1)

print(min(tup)) # Output: 1
print(max(tup)) # Output: 4

# 6. SLICIGN: Tuples suppot slicing to creat a new tuple from a subset of the original.
mytuple = (1, 2, 3, 4, 5)
sliced = mytuple[1:4]

print(sliced) # Output: (2, 3, 4)

# 7. UNPACKED: Tuples can be unpacked into individual variables.
my_tuple = (1, 2, 3, 4, 5, 6)
a, b, c, d, e, f = my_tuple

print(a, b, c, d, e, f)

