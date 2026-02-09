# Dictionary is a data type that stores data in terms of key - value pair.
# It is introduced by the use of curly brases{}.
# The values stored inside of a dictionary can be of any data type.
# To access the values in a dictionary we use keys.


phonebook = {
    "Benson": "0789675432",
    "Mary": "0798654532",
    "Bev":"0710667992"}

# Show the entire dictionary
print(phonebook)
print(type(phonebook))

# Print out Benson's number
print(phonebook["Benson"])

print("==============")

player = {
    "name": "Messi",
    "age": 40,
    "nationality": "Argentina",
    "teams": ["PSG","Barcelona", "Inter Miami"],
    "more": {"children":3,
             "residence": "US",
             "phone": ( 0710667992 ,0708087992 ,0796403276)}
}
 # print second contact
print(player[more[phone[1]]])

# Print Barcelona the second team he played for.
print(player["teams"[1]])