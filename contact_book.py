contacts = {}

def add_contact(name, number):
    contacts[name] = number
    print(name, "has been added!")

def show_contacts():
    if len(contacts) == 0:
        print("No contacts yet!")
    else:
        for name, number in contacts.items():
            print(name, ":", number)

def search_contact(name):
    if name in contacts:
        print(name, ":", contacts[name])
    else:
        print(name, "not found!")

def menu():
    while True:
        print("====================")
        print("1. Add contact")
        print("2. Show all contacts")
        print("3. Search contact")
        print("4. Quit")
        print("====================")
        
        choice = input("Choose an option: ")
        
        if choice == "1":
            name = input("Enter name: ")
            number = input("Enter number: ")
            add_contact(name, number)
            
        elif choice == "2":
            show_contacts()
            
        elif choice == "3":
            name = input("Enter name to search: ")
            search_contact(name)
            
        elif choice == "4":
            print("Goodbye Samson!")
            break
            
        else:
            print("Invalid option, try again!")

menu()
