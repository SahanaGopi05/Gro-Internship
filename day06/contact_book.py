
import json
import logging
from pathlib import Path

# Configure logging
logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("app.log", encoding="utf-8"),
        logging.StreamHandler()
    ],
    force=True
)

logger = logging.getLogger(__name__)

# JSON file location
file_path = Path("contacts.json")

# Load existing contacts when program starts
if file_path.exists():
    with open(file_path, "r") as file:
        contacts = json.load(file)

    logger.info("Existing contacts loaded successfully.")
else:
    contacts = {}
    logger.info("No existing contacts found. Starting with an empty contact book.")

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
        key = name.lower()

        if key in contacts:
            print("Contact already exists!")
            logger.error("Attempted to add a duplicate contact: %s", name)
        else:
            phone = input("Enter phone: ")
            email = input("Enter email: ")
            city = input("Enter city: ")

            contacts[key] = {
                "name": name,
                "phone": phone,
                "email": email,
                "city": city
            }

            print("Contact added!")
            logger.info("Contact added successfully: %s", name)

    elif choice == "2":
        name = input("Enter name: ").strip().lower()

        if name in contacts:
            print(contacts[name])
            logger.info("Contact searched successfully: %s", name)
        else:
            print("Contact not found!")
            logger.error("Contact not found: %s", name)

    elif choice == "3":
        name = input("Enter name: ").strip().lower()

        if name in contacts:
            contacts[name]["phone"] = input("New phone: ")
            contacts[name]["email"] = input("New email: ")
            contacts[name]["city"] = input("New city: ")

            print("Contact updated!")
            logger.info("Contact updated successfully: %s", name)
        else:
            print("Contact not found!")
            logger.error("Cannot update. Contact not found: %s", name)

    elif choice == "4":
        name = input("Enter name: ").strip().lower()

        if name in contacts:
            del contacts[name]

            print("Contact deleted!")
            logger.info("Contact deleted successfully: %s", name)
        else:
            print("Contact not found!")
            logger.error("Cannot delete. Contact not found: %s", name)

    elif choice == "5":
        sorted_contacts = sorted(
            contacts.values(),
            key=lambda contact: contact["name"].lower()
        )

        for contact in sorted_contacts:
            print(contact)

        logger.debug("Displayed all contacts.")

    elif choice == "6":
        city_count = {}

        for contact in contacts.values():
            city = contact["city"]
            city_count[city] = city_count.get(city, 0) + 1

        for city, count in city_count.items():
            print(city, ":", count)

        logger.debug("Displayed contact counts by city.")

    elif choice == "7":
        with open(file_path, "w") as file:
            json.dump(contacts, file, indent=4)

        print("Contacts saved! Goodbye!")
        logger.info("Contacts saved successfully. Contact Book closed.")
        break

    else:
        print("Invalid choice! Please try again.")
        logger.error("Invalid menu choice entered: %s", choice)
