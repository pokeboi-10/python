# Write a program that stores gross salary in variable.
# Using if...elif...else statements, determine the monthly contribution someone will pay.
gross_salary = (int(input("Enter Salary")))
if gross_salary >=500 and gross_salary <=5999:
    print(150)
elif gross_salary >=6000 and gross_salary <=7999:
    print(300)
elif gross_salary >=8000 and gross_salary <=11999:
    print(400)
elif gross_salary >=12000 and gross_salary <=14999:
    print(500)
elif gross_salary >=15000 and gross_salary <=19999:
    print(600)
elif gross_salary >=20000 and gross_salary <=24999:
    print(750)
elif gross_salary >=25000 and gross_salary <=29999:
    print(850)
elif gross_salary >=30000 and gross_salary <=49999:
    print(1000)
elif gross_salary >=50000 and gross_salary <=99999:
    print(1500)
else:
    print(2000)