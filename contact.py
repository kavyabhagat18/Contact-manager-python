def get_valid_number():
    while True:
        number = input("Enter your 10-digit contact number: ")
        if number.isdigit() and len(number) == 10:
            return number
        print("Invalid number! Please enter exactly 10 digits.")


def add_contact(contacts):
    print("\n--- Add Contact ---")
    number = get_valid_number()
    name = input("Enter name: ")
    contacts[number] = name
    print("Contact saved successfully!\n")


def display_contacts(contacts):
    print("\n--- Contact List ---")
    if not contacts:
        print("No contacts found.")
    else:
        for num, name in contacts.items():
            print(f"{name} : {num}")
    print()


def update_contact(contacts):
    print("\n--- Update Contact ---")
    number = input("Enter existing contact number: ")

    if number not in contacts:
        print("Contact not found!\n")
        return

    print("What do you want to update?")
    print("1. Name")
    print("2. Number")
    print("3. Both")

    choice = input("Enter choice (1/2/3): ")

    if choice == "1":
        new_name = input("Enter new name: ")
        contacts[number] = new_name

    elif choice == "2":
        new_number = get_valid_number()
        contacts[new_number] = contacts.pop(number)

    elif choice == "3":
        new_name = input("Enter new name: ")
        new_number = get_valid_number()
        contacts.pop(number)
        contacts[new_number] = new_name

    else:
        print("Invalid choice!")

    print("Contact updated successfully!\n")


def main():
    contacts = {}

    while True:
        print("==== CONTACT MANAGER ====")
        print("1. Add Contact")
        print("2. Display Contacts")
        print("3. Update Contact")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_contact(contacts)

        elif choice == "2":
            display_contacts(contacts)

        elif choice == "3":
            update_contact(contacts)

        elif choice == "4":
            print("Thank you for using Contact Manager!")
            break

        else:
            print("Invalid choice! Try again.\n")


if __name__ == "__main__":
    main()