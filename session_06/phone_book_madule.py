contact_list = []

def show_menu():
    print("1)Add Contact")
    print("2)Find By Family")
    print("3)Find By Number")
    print("4)Show list")
    print("0)Exit")
    option = int(input("Enter your option: "))
    print("-" * 20)
    return option

def show_contact_list(contact_list):
    print("Your cantact :")
    for contact in contact_list:
        print(f"{contact['name']:5} {contact['family']:5} {contact['number']:5} {contact['description']:5}")
    print("-" * 20)

def find_by_family(contact_list ,contact_family):
    for contact in contact_list:
        if contact['family'] == contact_family:
            print(contact)

def find_by_number(contact_list ,contact_number):
    for contact in contact_list:
        if contact['number'] == contact_number:
            return contact
    else:
        return None