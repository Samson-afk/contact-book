import random
import datetime

contacts = {}

def add_contact(name, number):
    contacts[name] = number
    print(f"{name} has been added!")

def show_contacts():
    if len(contacts) == 0:
        print("No contacts yet!")
    else:
        for name, number in contacts.items():
            print(f"{name} : {number}")

def search_contact(name):
    if name in contacts:
        print(f"Found! {name} : {contacts[name]}")
    else:
        print(f"{name} was not found!")

def save_contacts():
    with open("contacts.txt", "w") as file:
        for name, number in contacts.items():
            file.write(f"{name},{number}\n")
    print("Contacts saved!")

def load_contacts():
    try:
        with open("contacts.txt", "r") as file:
            for line in file:
                parts = line.strip().split(",")
                contacts[parts[0]] = parts[1]
        print("Contacts loaded!")
    except FileNotFoundError:
        print("Starting fresh!")

def menu():
    load_contacts()
    while True:
        print("====================")
        print("1. Add contact")
        print("2. Show all contacts")
        print("3. Search contact")
        print("4. Save and quit")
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
            save_contacts()
            print(f"Goodbye Samson!")
            break
        else:
            print("Invalid option!")

menu()
