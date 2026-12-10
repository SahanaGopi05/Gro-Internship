contacts = {}
while True:
    print("\n===== CONTACT BOOK =====")
    print("1. Add Contact")
    print("2. Search Contact")
    print("3. Update Contact")
    print("4. Delete Contact")
    print("5. List Contacts")
    print("6. Contacts per City")
    print("7. Exit")

    choice = input("Enter your choice: ")
    if choice == "1":
        name = input("Enter name: ").strip()

        if name.lower() in contacts:
            print("Contact already exists!")
        else:
            phone = input("Enter phone: ")
            email = input("Enter email: ")
            city = input("Enter city: ")

            contacts[name.lower()] = {
                "name": name,
                "phone": phone,
                "email": email,
                "city": city
            }

            print("Contact added successfully!")

    elif choice == "2":
        name = input("Enter name to search: ").strip().lower()

        if name in contacts:
            print(contacts[name])
        else:
            print("Contact not found!")

    elif choice == "3":
        name = input("Enter name to update: ").strip().lower()

        if name in contacts:
            phone = input("Enter new phone: ")
            email = input("Enter new email: ")
            city = input("Enter new city: ")
            contacts[name]["phone"] = phone
            contacts[name]["email"] = email
            contacts[name]["city"] = city
            print("Contact updated successfully!")
        else:
            print("Contact not found!")

    elif choice == "4":
        name = input("Enter name to delete: ").strip().lower()

        if name in contacts:
            del contacts[name]
            print("Contact deleted successfully!")
        else:
            print("Contact not found!")

    elif choice == "5":
        if not contacts:
            print("No contacts available.")
        else:
            sorted_contacts = sorted(
                contacts.values(),
                key=lambda contact: contact["name"].lower()
            )
            for contact in sorted_contacts:
                print(contact)

    elif choice == "6":
        city_count = {}

        for contact in contacts.values():
            city = contact["city"]

            if city in city_count:
                city_count[city] += 1
            else:
                city_count[city] = 1

        print("Contacts per city:")
        for city, count in city_count.items():
            print(city, ":", count)
    elif choice == "7":
        print("Exiting Contact Book. Goodbye!")
        break
    else:
        print("Invalid choice! Please select 1 to 7.")
