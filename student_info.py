first_name = input("Please enter your first name: ")
surname = input("Please enter your surname: ")
age = int(input("Please enter your age: "))
favorite_number = float(input("Please enter your favorite number: "))

print(f"Hello {first_name} {surname}!")
print(first_name.upper()+" "+surname.upper())
print(first_name.title()+" "+surname.title())

print("The age in months is: "+ str(age * 12))
print("Your favorite number is: "+ str(round(favorite_number, 2)))

print("first_name: "+ str(type(first_name))+"\nsurname: "+ str(type(surname))+"\nage: "+ str(type(age))+"\nfavorite_number: "+ str(type(favorite_number)))