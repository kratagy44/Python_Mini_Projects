contacts = {}

while True:
    print("-----Contact Book App-----")
    print("1. Create Contact")
    print("2. View Contact")
    print("3. Update Contact")
    print("4. Delete Contact")
    print("5. Search Contact")
    print("6. Count Contact")
    print("7. Exit")

    choice = int(input("Enter your choice(1-7) = "))

    if choice == 1:
        name = input("Enter your name = ")
        if name in contacts:
            print(f"Contact name {name} already exsits!")
        else:
            age = int(input("Enter age = "))
            email = input("Enter email = ")
            mobile = input("Enter mobilr number = ")
            contacts[name] = {'age':age,'email':email,'mobile':mobile}
            print(f"Contact {name} has been created successufully!")

    elif choice == 2:
        name = input("Enter contact name to view = ")
        if name in contacts:
            contact = contacts[name]
            print(f"Name: {name}, Age: {age}, Mobile No.: {mobile}")
        else:
            print("Contact not found!")

    elif choice == 3:
        name = input("Enter name to update contact = ")
        if name in contacts:
            age = int(input("Enter age = "))
            email = input("Enter email = ")
            mobile = input("Enter mobilr number = ")
            contacts[name] = {'age':age,'email':email,'mobile':mobiile}
        else:
            print("Contact not found!")

    elif choice == 4:
        name = input("Enter contact name to delete = ")
        if name in contacts:
            del contacts[name]
            print(f"Contact name {name} has been deleted successfully!")
        else:
            print("Contact not found!")

    elif choice == 5:
        search_name = input("Enter contact name to search = ")
        found = False
        for name, contact in contacts.items():
            if search_name.lower() in name.lower():
                print(f"Found- Name: {name}, Age: {age}, Mobile No.: {mobile}, Email: {email}")
                found = True
        if not found:
            print("No contact found with that name!")

    elif choice == 6:
        print(f"Total contact in your book : {len(contacts)}")

    elif choice == 7:
        print("Closing the app....")
        break

    else:
        print("Invalid Input!")

