from library import Library
from utils import menu

lib = Library()

while True:

    menu()
    choice = input("Enter choice: ")

    if choice == "1":
        id = input("Book ID: ")
        title = input("Title: ")
        author = input("Author: ")
        lib.add_book(id, title, author)

    elif choice == "2":
        lib.show_books()

    elif choice == "3":
        id = input("Member ID: ")
        name = input("Name: ")
        lib.add_member(id, name)

    elif choice == "4":
        b = input("Book ID: ")
        m = input("Member ID: ")
        lib.issue_book(b, m)

    elif choice == "5":
        b = input("Book ID: ")
        m = input("Member ID: ")
        lib.return_book(b, m)

    elif choice == "6":
        print("Thank You!")
        break

    else:
        print("Invalid Choice")