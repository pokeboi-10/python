# Tuple
# It is an immutable type of list: It can not change.
# To introduce a tuple we use parenthesis.

counties = ("Nairobi","Mombasa","Nakuru","Eldoret","Kajiado","kisii")
print(counties)
print(type(counties))

#slicing tuples
print(counties[3:])
 
# Accessing items of tuple by use of indexes
print(counties[5])
 
# NOTE:Below willm generate an error
counties.append("Machakos")
print(counties)
