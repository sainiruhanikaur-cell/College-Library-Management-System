from library_functions import *
while True:
    print("\n")
    print("=" * 40)
    print("COLLEGE LIBRARY MANAGEMENT SYSTEM")
    print("=" * 40)
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Issue Book")
    print("5. Return Book")
    print("6. Delete Book")
    print("7. Total Books")
    print("8. Exit")
    choice = input("Enter Choice: ")
    if choice == "1":
        add_book()
    elif choice == "2":
        view_books()
    elif choice == "3":
        search_book()
    elif choice == "4":
        issue_book()
    elif choice == "5":
        return_book()
    elif choice == "6":
        delete_book()
    elif choice == "7":
        total_books()
    elif choice == "8":
        print("Thank you for using the Library System.")
        break
    else:
        print("Invalid Choice.")
    if choice != "8":
        input("\nPress Enter to continue...")
    