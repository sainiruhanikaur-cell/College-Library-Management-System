# College Library Management System

A simple, menu-driven Library Management System developed using Python. This project allows users to manage books in a college library through various operations such as adding, viewing, searching, issuing, returning, and deleting books.

## Features

- **Add Books:** Add new books with their ID, name, author, and quantity.
- **View Books:** Display the available books and their details.
- **Search Books:** Search for a book using its ID or name.
- **Issue Books:** Issue books to students and update the available quantity.
- **Return Books:** Return issued books and calculate fines for late returns.
- **Delete Books:** Remove books from the library records.
- **Total Books:** Display the total available quantity of books.
- **Fine Calculation:** Calculate a fine of ₹5 per day for every day beyond the 7-day borrowing period.

## Technologies Used

- Python 3
- Dictionaries
- Functions
- Conditional Statements
- Loops
- Modules and Imports

## Project Structure

```text
College-Library-Management-System/
│
├── main.py
├── library_functions.py
├── README.md
└── .gitignore
```

## How to Run the Project

1. Make sure Python 3 is installed on your system.
2. Download or clone this repository.
3. Open the project folder in VS Code or another Python editor.
4. Run the following command in the terminal:

```bash
python main.py
```

5. Follow the menu displayed in the terminal to perform library operations.

## Project Working

The project is divided into two Python files:

- `main.py`: Contains the main menu and controls the execution of the program.
- `library_functions.py`: Contains the functions responsible for performing different library management operations.

The program uses a Python dictionary to store book details during execution.

## Learning Outcomes

Through this project, I practised:

- Creating and using Python functions.
- Working with dictionaries to store and manage data.
- Implementing menu-driven programs.
- Using conditional statements and loops.
- Dividing a program into multiple modules.
- Importing functions from one Python file into another.

## Note

This is a beginner-level Python project. Book records are stored in memory using a dictionary, so the data is reset when the program is closed. Persistent storage and a database can be added in future versions.