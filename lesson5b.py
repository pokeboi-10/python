# Functions with parameters.
# Parameters are values that get passed as arguments given to a function inside of the parenthesis.
def greeting(name):
    print(f"{name} how are you? Hope everything is fine.")

greeting("Mkamburi")

print("=================================")
def message(names):
    print(f"Hello {names} We shall be having a meeting on monday at 10:00 am. Please avail yourself.")
message("Mkamburi")
message("Muthoni")
message("Joshua")

print("=================================")
# Create a function that accepts parameters to add two numbers.
def add(x, y):
    sum = x + y
    print("The sum of the two numbers is:", sum)
add(40, 50)