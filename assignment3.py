# Write a program that stores gross salary in variable.
# Using if...elif...else statements, determine the monthly contribution someone will pay.
gross_salary = (float(input("Enter Salary")))
number = 1000
formatted = "{:,.2f}".format(number)
print(formatted)
if gross_salary >=500 and gross_salary <=5999.00:
    print("Your monthly contribution is Ksh 150.00")
elif gross_salary >=6000 and gross_salary <=7999.00:
    print("Your monthly contribution is Ksh 300.00")
elif gross_salary >=8000 and gross_salary <=11999.00:
    print("Your monthly contribution is Ksh 400.00")
elif gross_salary >=12000 and gross_salary <=14999.00:
    print("Your monthly contribution is Ksh 500.00")
elif gross_salary >=15000 and gross_salary <=19999.00:
    print("Your monthly contribution is Ksh 600.00")
elif gross_salary >=20000 and gross_salary <=24999.00:
    print("Your monthly contribution is Ksh 750.00")
elif gross_salary >=25000 and gross_salary <=29999.00:
    print("Your monthly contribution is Ksh 850.00")
elif gross_salary >=30000 and gross_salary <=49999.00:
    print("Your monthly contribution is Ksh 1000.00")
elif gross_salary >=50000 and gross_salary <=99999.00:
    print("Your monthly contribution is Ksh 1500.00")
else:
    print(" Your monthly contribution is Ksh 2000.00")