contacts = {"Alice": "0630452366", "Bob": "0734846206", "Charlie": "0734846206"}

name = input("Enter the name of the person you want to search for: ")

if name.title() in contacts:
    print(f"Found! {name.title()}'s number is {contacts[name.title()]}")
else:
    print("Contact not found.")