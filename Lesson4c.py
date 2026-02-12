# A python for loop can be used to iterate throung a string, list, tuple, set, or dictionary.
name = "Joshua"
for letter in name:
    if letter == "h":
        print("The letter is h")
    else:
         print(letter)

print("=================================")
# Below is alist of counties.
# counties = ["Nairobi", "Mombasa", "Kisumu", "Nakuru", "Eldoret","Kajiado", "Machakos", "Meru", "Embu"]
# print(counties)

# for county in counties:
#     print(county)

# print("=================================")
# for county in counties:
#     if "Migori" in counties:
#         print("Migori is in the list of counties")
#         break
#     else:
#         print( "Migori is not in the list of counties")

# The for loop can also be used to iterate through a dictionary.
player ={
    "name": "Mbappe",
    "age": 25,
    "teams": ["PSG", "Real Madrid", "Barcelona"],
    "nationality": "France"

}
for key in player:
    print(key)

print("=================================")
for value in player:
    print(player[value])