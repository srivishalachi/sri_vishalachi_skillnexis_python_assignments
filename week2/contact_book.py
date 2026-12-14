# Contact Book using Dictionary
# Add, search, update, delete contacts.

contacts = {
        "raghul" : {
            "Phone" : "2563489625",
            "Email" : "raghul@gmail.com",
        }
}

def create():
    name = input("Enter name : ")
    if name not in contacts:
        phone = input("Enter phone number : ")
        if len(phone) != 10 and not phone.isdigit():
            print("Invalid phone number....")
            phone = input("Enter phone number : ") 
        email = input("Enter email : ")
        contacts.update({name:{"Phone" : phone,"Email" : email}})
        print("\n")
    else:
        print("This contact already exists...")

def search():
    name = input("Enter contact name : ")
    if name not in contacts:
        print("contact not found!!!")
    else:
        print(contacts.get(name))

def update():
    name = input("Enter contact name : ")
    if name not in contacts:
        print("contact not found!!!")
    else:
        phone = contacts[name]["Phone"]
        email = contacts[name]["Email"]

        print("\n1. Update phone\n2. Update email")
        choice = int(input("Enter option : "))
        match choice:
            case 1:
                updated_phone = input("Enter phone : ")
                if len(updated_phone) != 10 and not updated_phone.isdigit():
                        print("Invalid phone number....")
                        updated_phone = input("Enter phone number : ") 
                contacts[name]["Phone"] = updated_phone
                print("Phone number has updated...\n")
            case 2:
                updated_email = input("Enter Email : ")
                contacts[name]["Email"] = updated_email
                print("Email has updated...\n")

def delete():
        name = input("Enter contact name : ")
        if name in contacts:
            contacts.pop(name)
            print("contact deleted...")
        else:
            print("contact not found!!!\n")

def main():
    while True:
        print("1. Create contact")
        print("2. Search contact")
        print("3. Update contact")
        print("4. Delete contact")
        print("5. Exit")

        num = int(input("Enter option : "))
        match num:
            case 1:
                create()
            case 2:
                search()
            case 3:
                update()
            case 4:
                delete()
            case 5:
                print("Exiting the program...")
                break
            case _:
                print("Invalid option")
main()
