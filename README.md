# 🎓 Student Performance Manager

### A simple Python application to manage student records and track academic performance.

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.13-blue?logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Version-1.0-success" />
  <img src="https://img.shields.io/badge/Status-Completed-brightgreen" />
  <img src="https://img.shields.io/badge/Storage-JSON-orange" />
</p>

---

## 📌 About the Project

Student Performance Manager is a beginner-friendly Python project that allows users to manage student information, marks, and grades through a simple menu-driven interface.

I built this project to improve my Python programming skills and understand how concepts like functions, data structures, file handling, and exception handling work together in a real application.

The idea is simple: instead of manually maintaining student records, users can add, search, update, view, and delete records directly through the program.

## 📖 Quick Navigation

- [✨ Features](#-features)
- [⚙️ How It Works](#️-how-it-works)
- [💾 Data Storage](#-data-storage)
- [🛠️ Technologies](#️-technologies-used)
- [🚀 Getting Started](#-getting-started)
- [📚 What I Learned](#-what-i-learned)
- [🗺️ Future Roadmap](#️-future-roadmap)

---

## ✨ Features

| Feature | Description |
|---|---|
| ➕ Add Student | Add a new student with name, roll number and marks |
| 🔍 Search Student | Find a student using their roll number |
| 📋 Display Students | View all stored student records |
| ✏️ Edit Student | Update student details or subject marks |
| 🗑️ Delete Student | Remove a record with confirmation |
| 📊 Calculate Average | Calculate average marks |
| 🏆 Assign Grade | Automatically assign grades based on average marks |
| ✅ Input Validation | Prevent invalid names, roll numbers and marks |

## ⚙️ How It Works

The application follows a simple flow:

1. The program starts and loads previously saved student records.
2. A menu appears in the terminal.
3. The user selects an operation.
4. The program performs the selected operation.
5. Changes are saved to a JSON file.
6. The user can continue using the menu until they choose to exit.

### 🔄 Project Workflow

```text
       Start Application
               |
               v
       Load Student Data
               |
               v
          Show Menu
               |
       +-------+-------+
       |       |       |
       v       v       v
      Add    Search   Display
       |       |       |
       +-------+-------+
               |
               v
         Edit / Delete
               |
               v
        Save Changes
               |
               v
        Continue / Exit
```

## 💾 Data Storage

This project uses a JSON file named `students.json` to store student records.

Each student record contains:
- Name
- Roll number
- Marks in Maths
- Marks in Science
- Marks in English

Whenever a record is added, edited, or deleted, the updated information is saved to the file.

This allows the application to retain student data even after it is closed and reopened.

## 🛠️ Technologies Used

- **Python:** Main programming language.
- **JSON:** Used for storing student records.
- **Git:** Used for version control.
- **GitHub:** Used to host and manage the project.

## 🚀 Getting Started

Want to try the project on your system?

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/Student-Performance-Manager.git
```

### 2. Open the project folder

```bash
cd Student-Performance-Manager
```

### 3. Run the application

```bash
python main.py
```

That's it! Follow the menu displayed in your terminal.

## 📚 What I Learned

Building this project helped me understand how different Python concepts can be combined to create a working application.

Some important concepts I practised:

- Functions and modular programming
- Lists and dictionaries
- Conditional statements and loops
- Input validation
- Exception handling
- File handling
- JSON data storage
- CRUD operations
- Git and GitHub

## 🗺️ Future Roadmap

This is just Version 1.0. I plan to improve the project by adding more features as I learn new technologies.

- [x] **Version 1.0:** Build a menu-driven CLI application.
- [x] Add, search, display, edit and delete student records.
- [x] Add input validation and JSON file storage.
- [ ] **Version 2.0:** Build a graphical interface using Tkinter.
- [ ] **Version 3.0:** Integrate SQLite for database management.
- [ ] **Version 4.0:** Explore PostgreSQL and FastAPI.
- [ ] Add student performance reports and visualizations.

## 🌱 A Little Note

This project started as a way to practise Python, but it became an opportunity to understand how an application is built step by step.

There is still a lot to learn and improve, and that's exactly what makes this project exciting.

**Built with Python, curiosity, and a little bit of patience. ❤️**

---

<p align="center">
  ⭐ If you find this project interesting, consider giving it a star!
</p>


## Version 2.0 – Tkinter GUI

The Student Performance Manager now includes a graphical user interface built using Python's Tkinter library.

### New Features
- Desktop application interface
- Add student records through input forms
- View student records in a table
- Search students using roll numbers
- Edit existing student details
- Delete student records with confirmation
- Automatic average and grade calculation
- JSON-based data persistence
- Input validation and error handling

### Technologies Used
- Python
- Tkinter
- JSON
- Git and GitHub

### How to Run

1. Clone the repository.
2. Open the project folder in VS Code.
3. Run the following command:

```bash
python gui.py
```

### Project Versions
- v1.0 – Command Line Interface
- v2.0 – Tkinter Graphical User Interface
- v3.0 – Planned SQLite Database Integration
- v4.0 – Planned FastAPI Backend


<img width="745" height="485" alt="image" src="https://github.com/user-attachments/assets/66e7076f-633a-4a8d-86c3-a2dc199ebad5" />
