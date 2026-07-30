# Initialize the contacts dictionary
contacts = {}


def add_contact(name, phone):
    contacts[name] = phone


def search_contact(name):
    return contacts.get(name, "Not found")


if __name__ == "__main__":
    # Add contacts
    add_contact("Arun", "9876543210")
    add_contact("prinya", "9123456780")

    # Search and print results
    print("Arun's number:", search_contact("Arun"))
    print("Search kabir:", search_contact("kabir"))
