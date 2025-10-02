# python implicitly as well as explicitly typecasts the datatype of the variable

# implicit type conversion

firstVariable = 5
secondVariable = 3.14

result = firstVariable + secondVariable

print(
    result
)  # here integer and float are added to create float variable, this is implicit conversion


# to find the type we can write print(type(variableName))
print(type(result))


# explicit type converstion

integerVariable = 21
changingVariable = float(integerVariable)  # this changes the variable from int to float

print(changingVariable, type(changingVariable))

#to change the type we can write newVariable = dataType(oldVariablename)
