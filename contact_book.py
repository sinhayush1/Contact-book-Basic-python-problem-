# ===== Contact Book =====
# 1. Add Contact
# 2. View Contacts
# 3. Search Contact
# 4. Delete Contact
# 5. Exit


contacts = []


def add_contact():
    name = input("Enter your name: ").strip()
    phone_number = input("Enter your phone number: ").strip()

    for i in range(len(contacts)):
        if contacts[i][0].lower() == name.lower():
            print("Contact already exists")
            return

    contacts.append([name, phone_number])
    print(f"Contact {name} successfully added")


def view_contacts():
    if not contacts:
        print("No contacts found")
    else:
        print("\n===== Contact List =====")
        for i in range(len(contacts)):
            print(f"{i + 1}. Name: {contacts[i][0]} | Phone: {contacts[i][1]}")


def search_contact():
    search_name = input("Enter the name to search: ")
    found = False

    for i in range(len(contacts)):
        if contacts[i][0].lower() == search_name.lower():
            print("\nContact Found")
            print(f"Name : {contacts[i][0]}")
            print(f"Phone: {contacts[i][1]}")
            found = True
            break

    if not found:
        print("Contact not found")


def delete_contact():
    delete_name = input("Enter the contact to be deleted: ")
    found = False

    for i in range(len(contacts)):
        if contacts[i][0].lower() == delete_name.lower():
            contacts.pop(i)
            print(f"Contact {delete_name} deleted successfully")
            found = True
            break

    if not found:
        print("Contact not found")


def main():

    while True:
        print("\n========== Contact Book ==========")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Delete Contact")
        print("5. Exit")

        choice = int(input("Enter your choice (1-5): "))

        match choice:
            case 1:
                add_contact()

            case 2:
                view_contacts()

            case 3:
                search_contact()

            case 4:
                delete_contact()

            case 5:
                print("Thank you for using Contact Book!")
                break

            case _:
                print("Invalid choice")


main()