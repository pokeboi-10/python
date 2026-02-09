# pthgon lists.
# A list in python is a collection of items that are ordered in a certain way.
# A list is introduced by the use of [].
# The items of a list are stored inside indexes. Note: in programming we start counting from index zero [0].
# A list is mutable i.e contents of a  list are changeable.

cars = ["Bmw","Benze","Hiance","Prado","Probox"," Mclarel","Range"]
print(cars)
print(type(cars))

# Accessing items of a list
print(cars[2])
print("The car on index four is",cars[4])

# list slicing: This is creating a list from a given  bigger list.
print(cars[4:])

# Printing from indexc zero to index three
print(cars[:4])

# Printing from Hiance to Probox
print(cars[2:5])

# List - Mutability
# we use the function append to add items at the end of a list.
cars.append("Mercedes")
print(cars)

cars.append("Subaru")
print(cars)

# We use the pop function to remove an item at the end of a listt.
cars.pop()
print(cars)

# We can use an index to add item to a list.
cars[5] = "Pajero"
print(cars)

# We can use the sort fuction to sort our items in alphabetical order.
cars.sort()
print(cars)

del cars[4]