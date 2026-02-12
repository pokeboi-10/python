# Test 1.
# By use of functions that accepts parameters, calculate the simple interest given principle as 45000, rate as 5% and time taken is 8 years. (si = p*r*t/100)
# Use the same function inside of a loop to calculate two other simple interests. Note use your own principal, rate and time values.
def simpleinterest(p, r, t):
    interest = (p*r*t)/100
    print("The simple interest is:", interest)
simpleinterest(45000, 7, 8)
simpleinterest(60000, 5, 4)
simpleinterest(25000, 6, 4)