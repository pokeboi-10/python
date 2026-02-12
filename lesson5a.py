# Python Functions.
# They are a block of code/statements that performs a given task/action.They can be reused throughout the program to perform different tasks.
# Functions are defined using the def(define) keyword. 
# We have two main types of functions. i.e:
# 1. Inbuilt functions: They come pre-installed with the interpreter e.g print(), input(), len() etc.
# 2. User defined functions: They are created by a programmer to solve a given task.
# To define a function u need to give it a name followed by parenthesis.
# For the function it is usually indented and to invoke a function we use a function name.


def greetings():
    print("Hello, how are you?")

# Below we call/ invoke the function by use of its name.
greetings()


print("=================================")
# Addition function.
def addition():
    num1 = 40
    num2 = 50
    sum = num1 + num2
    print("The sum of num1 and num2:", sum)
addition()

print("=================================")
# Create a function that is able to multiply 3 values.
def multiplication():
    number1 = 4
    number2 = 16
    number3 = 5
    product = number1 * number2 * number3
    print("The product of the numbers are:", product)

multiplication()

print("==================================")
# Below is a division function.
def divide():
    number1 = int(input("Enter the first number: "))
    number2 = int(input("Enter the second number: "))
    quotient = number1 / number2
    print("The answer is:", quotient)
    print("-------")

for function in range(3):
    divide()
