contacts = []
def add_contact():
    name = input("Enter name: ")
    phone = input("Enter phone no: ")
    email = input("Enter email: ")
    contact = {
        "name": name,
        "phone": phone,
        "email": email
    }
    contacts.append(contact)
    print(f"Contact {name} added successfully")

def view_contact():
    if not contacts:
        print("No contacts found")
    else:
        print("\n=== Contact List =====")
    for idx, contact in enumerate(contacts, start = 1):
        print(f"{idx}. Name: {contact['name']}| Phone: {contact['phone']}| Email: {contact['email']}")

def search_contact():
    name = input("Enter name to search: ")
    found = False
    for contact in contacts:
        if contact['name'].lower() == name.lower():
            print(f"Found: Name {contact['name']}| Phone: {contact['phone']}| Email: {contact['email']}")
            found = True
            break
        else:
            print("Contact not found")

def delete_contact():
    name = input("Enter name to delete: ")
    for contact in contacts:
        if contact['name'].lower() == name.lower():
            contacts.remove(contact)
            print(f"{name} deleted")
        else:
            print("contact not found")

def menu():
    while True:
        print("\n ======= CONTACTS LIST MENU ===========")
        print("1. Add Contact")
        print("2.View Contacts")
        print("3. Search Contact")
        print("4. Delete Contact")
        print("5. Exit")

        choice = input("Enter option 1-5: ")
        if choice == "1":
            add_contact()
        elif choice == "2":
            view_contact()
        elif choice == "3":
            search_contact()
        elif choice == "4":
            delete_contact()
        elif choice == "5":
            print("Goodbye, have a nice day")
        else:
            print("Invalid choice, pick an option from 1-6")
menu()