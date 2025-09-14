a = int(input("Enter your age: ")) 

# If statement no: 1
if(a % 2 == 0):
    print("a is even")
# End of If statement no: 1 

# If statement no: 2
if(a >= 18):
    print("You are above the age of 18")
    print("Good for you")
    
elif(a < 0):
    print("Invalid entered!!")

elif(a == 0):
    print("Invalid entered!!")
    
else:
    print("You are below the age of 18")
# End of If statement no: 2