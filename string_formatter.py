first_name = input("Please enter your first name: ")
last_name = input("Please enter your last name: ")
bio = input("Please enter a short bio message about yourself: ")

username = first_name[0].lower() + last_name.lower()
print("\n"+first_name.title(), last_name.title()+"\n")

bio_ = bio.strip()
print(bio_)
print("\nLength of bio: ", len(bio_))
bio_ = bio_.replace("I am", "I’m")
print(f"\nHey {first_name.title()}! \nYour username is {username}. \nYour bio is: {bio_}. \nIt has {len(bio_)} characters.")