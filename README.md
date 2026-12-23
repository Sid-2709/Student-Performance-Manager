# 🎓 Student Performance Manager

A Python-based desktop application to manage student records, marks, and academic performance.

## 📌 About the Project

Student Performance Manager is a Python project that evolved from a simple command-line application into a desktop application with a graphical interface and SQLite database integration.

The application allows users to add, view, search, update, and delete student records. It also calculates average marks and assigns grades automatically.

I built this project to strengthen my Python programming skills and gain practical experience with GUI development, database management, and CRUD operations.

## ✨ Features

- **Add Student:** Add student details and subject marks.
- **View Students:** Display all student records in a table.
- **Search Student:** Find records using a roll number.
- **Update Student:** Edit existing student details and marks.
- **Delete Student:** Remove student records with confirmation.
- **Calculate Average:** Automatically calculate average marks.
- **Grade Calculation:** Assign grades based on academic performance.
- **Input Validation:** Handle invalid inputs and duplicate roll numbers.
- **Data Persistence:** Store records in an SQLite database.
- **JSON Migration:** Transfer existing records from the earlier JSON-based version into SQLite.

## 🚀 Project Evolution

| Version | Development |
|---|---|
| v1.0 | Command-line application using Python |
| v2.0 | Desktop GUI using Tkinter |
| v3.0 | SQLite database integration |

### Version 1.0 — Command Line Interface

- Menu-driven student record management.
- Add, search, display, edit, and delete operations.
- JSON-based data storage.

### Version 2.0 — Graphical User Interface

- Desktop interface built using Tkinter.
- Forms for adding and editing student records.
- Table-based display of student information.
- Search and delete functionality.
- Input validation and error handling.

### Version 3.0 — SQLite Integration

- Integrated SQLite for structured data storage.
- Implemented database operations in a separate `database.py` module.
- Added CRUD operations using SQL queries.
- Used parameterized SQL queries.
- Migrated existing JSON records into the SQLite database.

## 🛠️ Technologies Used

- **Python** — Application logic and functionality.
- **Tkinter** — Graphical user interface.
- **SQLite** — Database management and persistent storage.
- **SQL** — Database queries and CRUD operations.
- **JSON** — Data storage in earlier versions.
- **Git and GitHub** — Version control and project hosting.

## 📂 Project Structure

```text
Student-Performance-Manager/
│
├── main.py          # Command-line application (v1.0)
├── gui.py           # Tkinter desktop application
├── database.py      # SQLite database operations
├── students.json    # Earlier JSON data (if retained)
├── .gitignore
└── README.md
```

The `students.db` database file is created automatically when the application initializes the database.

## ⚙️ Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/Sid-2709/Student-Performance-Manager.git
```

### 2. Navigate to the project folder

```bash
cd Student-Performance-Manager
```

### 3. Run the application

```bash
python gui.py
```

The application will initialize the SQLite database and open the graphical interface.

**Note:** Python 3 must be installed. Tkinter and SQLite are included with most standard Python installations.

## 📚 Concepts Practised

Working on this project helped me gain practical experience with:

- Python functions and modular programming
- Lists and dictionaries
- File handling and JSON
- Exception handling and input validation
- GUI development using Tkinter
- SQL queries and SQLite
- CRUD operations
- Database connections and cursors
- Parameterized SQL queries
- Data migration
- Git and GitHub

## 🗺️ Future Scope

- Develop a backend using FastAPI.
- Explore PostgreSQL integration.
- Add student performance reports and visualizations.
- Improve the application's interface and functionality.

## 🖥️ Application Preview

Here's a look at the Student Performance Manager desktop interface:

<img width="1492" height="856" alt="image" src="https://github.com/user-attachments/assets/6fcffbf2-5e63-43bf-9e1e-595c1a415413" />

