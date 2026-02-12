# Nested if statements.
# Is an if statement that is contained inside another if statement.

age = 20
weight = 50

if age > 18:
    if weight >50:
        print("you are eligible to donate blood")
    else:
        print("you are not eligible to donate blood because of your weight")
else:
    print("you are not eligible to donate blood because of your age")