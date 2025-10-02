# Variable declaration
import sys

firstVariabe = 50000
secondVariable = firstVariabe
print(secondVariable)

firstVariabe = 15
print(secondVariable)
print(firstVariabe)

print(sys.getrefcount(50000))
secondVariable = 22

print(sys.getrefcount(50000))

# in this case the first variable is changed, but that doesnot effect the second variable, because second variable is not storing the value, instead it is storing
# the reference to the value which is not changed

# Datatypes in Python

# Numeric Datatypes
integer = 1  # integer numbers
floating = 3.14  # decimal numbers
complexNumber = 2 + 3j  # real and imaginary parts so complex number

# Sequence Types

myString = "What is my name"
myList = [1, 2, 3]
myTuple = (10, 20, 30)

# boolean
isSummar = True
isGood = False


# Set Datatypes

mySet = {
    1,
    2,
    3,
    4,
    6,
    7,
    3,
    4,
}  # here all the duplicate items are automatically removed from the set
mySet.add(8)
print(mySet)

# mapping types

myDictionary = {"a": 1, "b": 2} #like object in JS, key value pairs
print(myDictionary)


