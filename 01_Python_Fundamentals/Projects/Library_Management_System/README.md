# Library Management System

A Python-based console application built using Object-Oriented Programming (OOP). It provides functionality to manage books, library members, and borrowing/returning operations with JSON-based data persistence.

## Features

### Book Management
- Add, view, search, update, and delete books.
- Validate unique book IDs.
- Prevent deletion of currently borrowed books.

### Member Management
- Register and view members.
- Search, update, and delete members.
- Validate unique member IDs.
- Validate Pakistani mobile numbers.
- Prevent deletion of members with loan history.

### Loan Management
- Borrow available books.
- Return borrowed books.
- Track borrowing and return dates.
- Calculate due dates.
- Detect overdue loans.
- Prevent returning an already returned loan.

### Reports
- Available books
- Borrowed books
- Total books and members
- Total loans
- Active and returned loans
- Overdue loans

### Data Persistence
- Save application data in JSON format.
- Load saved data when the application starts.
- Preserve books, members, and loan records between restarts.

## Technologies Used

- Python 3
- Object-Oriented Programming (OOP)
- JSON
- datetime
- pathlib
- Git and GitHub

## Project Structure

```text
Library_Management_System/
├── data/
│   └── library_data.json
├── models/
│   ├── book.py
│   ├── loan.py
│   └── member.py
├── services/
│   └── library.py
├── main_handler.py
└── README.md
```

## How to Run

Clone the repository:

```bash
git clone https://github.com/AhmadAmanullah/AI_ML_Engineering_Journey.git
```

Navigate to the project:

```bash
cd AI_ML_Engineering_Journey/01_Python_Fundamentals/Projects/Library_Management_System
```

Run the application:

```bash
python3 main_handler.py
```

## Learning Objectives

This project helped me practice:

- Python fundamentals
- Classes and objects
- Object relationships
- Lists and dictionaries
- Loops and conditional statements
- Exception handling
- Type hints
- JSON serialization and deserialization
- File handling
- Date and time handling
- Modular project organization

## Future Improvements

- Automated unit testing
- Better JSON error handling
- SQLite or PostgreSQL integration
- FastAPI backend
- Web-based user interface

## Author

**Ahmad Amanullah**

GitHub: [AhmadAmanullah](https://github.com/AhmadAmanullah)

---

Part of my Python and AI/ML Engineering learning journey.