set1 = {1, 2, 3}
set2 = {3, 4, 5}

#Using add() method
set1.add(6)
print(set1) # Qutput: {1, 2, 3, 6}

# Using difference() method
print(set1.difference(set2)) # Output: {1, 2, 6}

# Using intersection() method
print(set1.intersection(set2)) # Output: {3}

# Using union() method
print(set1.union(set2)) # Output: {1, 2, 3, 4, 5, 6}

# Using issubset() method
print({1, 2}.issubset(set1)) # Output: True

# Using issuperset() method
print(set1.issuperset({1, 2})) # output: True

# Using pop() method
print(set1.pop()) # Output: An arbitrary element from set1

# Using clear() method
set1.clear()
print(set1) # Output: set()



