Python:

- Programming language founded in 1991
- Built on top of C
- If you are installing Python that means you are installing CPython by default means it is implementation of python written in c
- This means python is a highlevel language and it is easy to read
- python requires program to be understood
- that program is called interpter and that interpreter is written in C.

  - This interpreter is responsible for reading, converting into bytecode, and running the bytecode into PVM (python virtual machine)

- It uses indentation rather than braces

How does code works?

- We write the code in .py extension
- the interpreted reads the code line by line (not compiled)
- then the code is translated to bytecode

  - Bytecode is a set of instruction to be run by Python Virtual Machine
  - like assembly language program for Microprocessor

- Python code are not compiled instead they are interpreted
- bytecode + interpreter allows the code to run anywhere without fully compiling the code
- Program.py runs on any OS but program.exe made from C/C++ will run on Window but not on other OS.

# Variables and Datatypes in Python

- Variables are the names that refers to the values stored in memory, meaning when we write x=10 in python
  it actually stores the value in a memory slot, the value is always object, and python stores the object(value ) in that
  memory location
  That object is not only the raw value, it is combination like, ## value itself ## type information type definition of the object (integer, string, list etc) ## How many other reference are pointing to it ## other metadatas for garbage collection and so on

  SO the object is stored in the memory space, and then that memory space has a location address, this address is what stored in variable,
  so we can say that variable stores the reference to the memory location where the data is stored
  Kinda like C pointer but not C pointer

  To declare variable in Python simply variable_name = value

- the value remains in the memory location, until and unless there are at least 1 variable referencing to it
  if there are no any variable referencing it, the memory is freed, as its count of references becomes 0
- to get how many variables are referencing the value we can simply " print(sys.getrefcount(value))"

# Datatypes in Python

categories Include
a. Numeric - int, float, complex number
b. Boolean - bool(true,false)
c. set type - set, frozenSet
d. mapping Type -dict
e. sequence type - string, list, tuple, range
f. none type

# Type conversion

    ## things to remember
        - float to integer, the decimal and anything followed is removed
        - string to number is possible if the string is numeric, else it will cause error
        - boolean value if it is 0, "",[],{} then it shows false else it shows true

# Operators and Expressions in Python

    - There are arithmatic operators like
        addition (+), subtraction (-), multiplication (*), division(/)
        floor division // eg: 5/2=2.4 but 5//2 =2 returns the floor value truncating the decimals
        reminder(modulus) %
        exponentiation ** eg 2**3 = 8

    - Assignment operators
        assign or equals to operator =
        add and assign  +=  eg. x+=3 means x=x+3
        subtract,multiply,divide and assig [-=] [*=] [/=]
        floor divide and assign [//=]
        modulus and assign [%=]
        exponentiation and assign [**=]

    - Comparision Operator
        == Equal
        != not Equal
        > or < greate or less than
        <= or >= greater or equal and less or equal

    - Logical Operator

        and both variable true then true
        or one of the variable is true then true
        not opposite of the boolean value


    - Membership operators
        check if there is value in a collectoion

        in eg, 3 in [1,2,3] return true if there is and false if there is not
        not in eg, 5 not in [1,2,3] returns true if there is not and false if there is

    - identity operator
        if 2 object are same in memory then it returns true, esle false

        eg a=5, b=a then a is b returns true

        and a is not b returns false

# input and output in python

    Basically for output the main function is print
    - print can be used to print single value, multiple values, multiple values seperated by commas, and many more

    eg: print(varName)
    print(varName, secVarName)
    print (varName, secVarName, sep=",")


    - for user input, we use input() function
    - this function takes promptMessage to be displayed as the argument
    eg: variable = input("Please enter the variable")
    this will ask for input to the user and store the reference in the variable

    few things to know,
    - the input is always a string, and should be changed to integer or any other format of datatype explicitly
    like if you want to ask for age and store it as integer
    eg: age = input("Enter your age")
    this will show age as string
    but
    age = int(input("Enter your age:"))
    this makes age as integer
