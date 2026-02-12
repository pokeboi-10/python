# Python modules.
# A python module is a file that contains python definitions,statements and/or functions.


def add():
    num1 = 10
    num2 = 30
    sum = num1 + num2
    print("The answer is:", sum)

def subtract():
    x = 45
    y = 30
    difference = x-y
    print("The difference is:", difference)    


def rectangleArea():
    length = int(input("Enter the length"))
    width = int(input("Enter the width"))

    area = length*width
    print("rectangleArea is:", area)

# These functions defined above in this particular file can be called into another file.
