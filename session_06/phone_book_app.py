from phone_book_madule import *
while True:
    option = show_menu()
    match option:
        case 1:
            Name = input("Enter name: ")
            Family = input("Enter family name: ")
            Number = input("Enter phone number: ")
            Description = input("Enter description: ")

            for contact in contact_list:
                if contact["number"] == Number:
                    print("Error: Number already exists")
                    break

                if not (contact["name"] != Name or contact["family"] != Family or contact[
                    "description"] != Description):
                    print("Error: contact Already Exists")
                    break
            else:
                contact = {"name": Name, "family": Family, "number": Number, "description": Description}
                contact_list.append(contact)
                print("contact Added")
        case 2:
            family = input("Enter family name: ")
            contact = find_by_family(contact_list,family)
            if contact:
                print("found:", contact)
                break
            else :
                print("Erorr: contact not found")
        case 3:
            number = input("Enter phone number: ")
            contact = find_by_number(contact_list,number)
            if contact:
                print("found:", contact)
            else:
                print("Erorr: contact not found")
        case 4:
            show_contact_list(contact_list)
        case 0:
            print("Exiting....")
            break
        case _:
            print("Erorr: Invalid option")

    print("-" * 20)

