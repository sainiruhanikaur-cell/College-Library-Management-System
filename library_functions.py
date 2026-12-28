# Dictionary to store books
books = {}
def add_book():
    book_id = input("Enter Book ID: ")
    if book_id in books:
        print("Book ID already exists!")
        return
    name = input("Enter Book Name: ").title()
    author = input("Enter Author Name: ").title()
    quantity = int(input("Enter Quantity: "))
    books[book_id] = {
        "name": name,
        "author": author,
        "quantity": quantity
    }
    print("Book added successfully!")
def view_books():
    if len(books) == 0:
        print("No books available.")
        return
    print("\nBOOK LIST")
    print("-" * 50)
    for book_id, details in books.items():
        print("Book ID :", book_id)
        print("Name    :", details["name"])
        print("Author  :", details["author"])
        print("Quantity:", details["quantity"])
        print("-" * 50)
def search_book():
    keyword = input("Enter Book ID or Book Name: ").strip().lower()
    found = False
    for book_id, details in books.items():
        if keyword == book_id.lower() or keyword == details["name"].lower():
            print("\nBook Found")
            print("Book ID :", book_id)
            print("Name    :", details["name"])
            print("Author  :", details["author"])
            print("Quantity:", details["quantity"])
            found = True
            break
    if not found:
        print("Book not found.")
def issue_book():
    student_name = input("Enter Student Name: ").title()
    book_id = input("Enter Book ID: ")
    if book_id not in books:
        print("Book does not exist.")
        return
    if books[book_id]["quantity"] <= 0:
        print("Book not available.")
        return
    issue_day = int(input("Enter Issue Day (1-31): "))
    books[book_id]["quantity"] -= 1
    books[book_id]["issued_to"] = student_name
    books[book_id]["issue_day"] = issue_day
    print("Book issued successfully!")
def return_book():
    book_id = input("Enter Book ID: ")
    if book_id not in books:
        print("Book not found.")
        return
    if "issue_day" not in books[book_id]:
        print("This book is not currently issued.")
        return
    return_day = int(input("Enter Return Day (1-31): "))
    issue_day = books[book_id]["issue_day"]
    days_used = return_day - issue_day
    fine = 0
    if days_used > 7:
        fine = (days_used - 7) * 5
    books[book_id]["quantity"] += 1
    del books[book_id]["issued_to"]
    del books[book_id]["issue_day"]
    print("\nBook Returned Successfully")
    print("Days Used :", days_used)
    print("Fine      : Rs.", fine)
def delete_book():
    book_id = input("Enter Book ID to delete: ")
    if book_id in books:
        del books[book_id]
        print("Book deleted successfully.")
    else:
        print("Book not found.")
def total_books():
    total = 0
    for details in books.values():
        total += details["quantity"]
    print("Total Books Available:", total)