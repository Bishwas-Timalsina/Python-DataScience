# here the Input and output is explained

firstVar = "hello"
secondVar = "world"

print(firstVar)
print(firstVar, secondVar)

print(firstVar, secondVar, sep="/")


# for input in python

userName = input("Please enter your username:")
print("My username is", userName)

age = input("Enter your age")
print(age, type(age))

ageInt = int(input("Enter your age"))
print(ageInt, type(ageInt))

# always typecast input if needed in other datatype than string
# can use map, split to accept multiple input

# first, second = int(input("Enter multiple input: ").split()) # this is not possible because split works on string not in integers
first, second = input("Enter multiple input: ").split()
print("First = ", first, "second=", second)

# then the variable can be individually typecasted
