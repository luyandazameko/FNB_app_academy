contacts = [{'name': 'Luyanda', 'phone': '0630452266', 'email': 'luyandazameko@gemail.com' }]

def add_contact(name, phone, email):
    new_contact = {'name': name, 'phone': phone, 'email': email}
    contacts.append(new_contact)
    print(f"Contact {name} added successfully.")


def search_contact(name):
    for contact in contacts:
        if contact['name'].lower() == name.lower():
            return contact
    return None

def delete_contact(name):
    for contact in contacts:
        if contact['name'].lower() == name.lower():
            contacts.remove(contact)

def view_all():
    if not contacts:
        print("No contacts found.")
    else:
        for contact in contacts:
            print(f"Name: {contact['name']}, Phone: {contact['phone']}, Email: {contact['email']}")      


while True:
    choice = input("choose an action (1=Add, 2=Search, 3=Delete, 4=View All, 5=Exit): ")
    if choice == '1':
        name = input("Enter name: ")
        phone = input("Enter phone: ")
        email = input("Enter email: ")
        add_contact(name, phone, email)
    elif choice == '2':
        name = input("Enter name to search: ")
        contact = search_contact(name)
        if contact:
            print(f"Found contact: Name: {contact['name']}, Phone: {contact['phone']}, Email: {contact['email']}")
        else:
            print("Contact not found.")
    elif choice == '3':
        name = input("Enter name to delete: ")
        delete_contact(name)
        print(f"Contact {name} deleted successfully.")
    elif choice == '4':
        view_all()
    elif choice == '5':
        print("Exiting...")
        break
    else:
        print("Invalid choice. Please try again.")