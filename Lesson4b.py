# Loops - a way to repeat a block of code until a certain condition is met.
# A loop is a control structure that allows us to execute a block of code repeatedly until a certain condition is met.
# There are two types of loops in Python: for loops and while loops.
# The syntaxt for a for loop is: 

"""
for variable in range(n):
    # block of code to be executed
"""
for greeting in range(5):
    print("Hello Joshua")

print("=================================")

for number in range(10, 20):
    print(number)

print("=================================")
# find the even numbers from the range os 50 to 71.
for number in range(50, 71,2):
        print(number)

print("=================================")
# Create a python program that prints the odd numbers from 100 to 150.
for number in range(101,150,2):
     print(number)

print("=================================")
# Create a program tha prints multiples of 3 from 200 to 150.
for number in range(201, 1499, -3):
    print(number)

print("=================================")
# Create a python program that prints the leaps in between 2000 and 2024.
for year in range(2000,2025,4):
     print(year)