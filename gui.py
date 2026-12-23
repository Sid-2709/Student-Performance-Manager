
import tkinter as tk
from tkinter import ttk, messagebox
import json
import database

FILE_NAME = "students.json"


def load_students():
    try:
        with open(FILE_NAME, "r") as file:
            data = json.load(file)
            return data.get("students", [])

    except (FileNotFoundError, json.JSONDecodeError):
        return []


def convert_marks(marks):
    if isinstance(marks, list):
        marks = {
            "Maths": marks[0],
            "Science": marks[1],
            "English": marks[2]
        }

    return marks


def calculate_average(marks):
    marks = convert_marks(marks)
    return sum(marks.values()) / len(marks)


def calculate_grade(average):
    if average >= 90:
        return "O"
    elif average >= 80:
        return "E"
    elif average >= 70:
        return "A"
    elif average >= 60:
        return "B"
    elif average >= 50:
        return "C"
    elif average >= 40:
        return "D"
    else:
        return "Fail"


def migrate_json_to_database():
    old_students = load_students()

    for student in old_students:
        roll_no = int(student["roll_no"])
        marks = convert_marks(student["marks"])

        if database.search_student(roll_no) is None:
            database.add_student(
                roll_no,
                student["name"],
                marks["Maths"],
                marks["Science"],
                marks["English"]
            )


def refresh_table():
    for item in student_table.get_children():
        student_table.delete(item)

    students = database.get_all_students()

    for student in students:
        roll_no, name, maths, science, english = student

        marks = {
            "Maths": maths,
            "Science": science,
            "English": english
        }

        average = calculate_average(marks)
        grade = calculate_grade(average)

        student_table.insert(
            "",
            "end",
            values=(
                name,
                roll_no,
                maths,
                science,
                english,
                f"{average:.2f}",
                grade
            )
        )


def open_add_student():
    form_window = tk.Toplevel(root)
    form_window.title("Add Student")
    form_window.geometry("400x430")
    form_window.resizable(False, False)

    tk.Label(
        form_window,
        text="ADD NEW STUDENT",
        font=("Arial", 16, "bold")
    ).pack(pady=20)

    fields = {}

    subjects = [
        "Student Name",
        "Roll Number",
        "Maths",
        "Science",
        "English"
    ]

    for subject in subjects:
        frame = tk.Frame(form_window)
        frame.pack(pady=8)

        tk.Label(
            frame,
            text=subject + ":",
            width=12,
            anchor="w"
        ).pack(side="left")

        entry = tk.Entry(frame, width=25)
        entry.pack(side="left")

        fields[subject] = entry

    def save_student():
        name = fields["Student Name"].get().strip()
        roll_text = fields["Roll Number"].get().strip()

        if not name:
            messagebox.showerror("Invalid Input", "Enter student name.")
            return

        if not roll_text.isdigit() or int(roll_text) <= 0:
            messagebox.showerror("Invalid Input", "Enter a valid roll number.")
            return

        roll_no = int(roll_text)

        if database.search_student(roll_no):
            messagebox.showerror("Duplicate", "Roll number already exists.")
            return

        try:
            maths = int(fields["Maths"].get())
            science = int(fields["Science"].get())
            english = int(fields["English"].get())

        except ValueError:
            messagebox.showerror("Invalid Input", "Marks must be numbers.")
            return

        marks = {
            "Maths": maths,
            "Science": science,
            "English": english
        }

        for subject, value in marks.items():
            if value < 0 or value > 100:
                messagebox.showerror(
                    "Invalid Marks",
                    subject + " marks must be between 0 and 100."
                )
                return

        database.add_student(
            roll_no,
            name,
            maths,
            science,
            english
        )

        refresh_table()

        messagebox.showinfo("Success", "Student added successfully!")
        form_window.destroy()

    tk.Button(
        form_window,
        text="Save Student",
        width=18,
        command=save_student
    ).pack(pady=15)

    tk.Button(
        form_window,
        text="Close",
        width=18,
        command=form_window.destroy
    ).pack()


def open_view_students():
    refresh_table()


def open_search_student():
    search_window = tk.Toplevel(root)
    search_window.title("Search Student")
    search_window.geometry("350x200")
    search_window.resizable(False, False)

    tk.Label(
        search_window,
        text="SEARCH STUDENT",
        font=("Arial", 16, "bold")
    ).pack(pady=20)

    tk.Label(search_window, text="Enter Roll Number:").pack()

    roll_entry = tk.Entry(search_window)
    roll_entry.pack(pady=10)

    def search_student():
        roll_text = roll_entry.get().strip()

        if not roll_text.isdigit() or int(roll_text) <= 0:
            messagebox.showerror("Invalid Input", "Enter a valid roll number.")
            return

        student = database.search_student(int(roll_text))

        if student is None:
            messagebox.showerror("Not Found", "Student does not exist.")
            return

        roll_no, name, maths, science, english = student

        marks = {
            "Maths": maths,
            "Science": science,
            "English": english
        }

        average = calculate_average(marks)
        grade = calculate_grade(average)

        messagebox.showinfo(
            "Student Found",
            f"Name: {name}\n"
            f"Roll Number: {roll_no}\n"
            f"Maths: {maths}\n"
            f"Science: {science}\n"
            f"English: {english}\n"
            f"Average: {average:.2f}\n"
            f"Grade: {grade}"
        )

    tk.Button(
        search_window,
        text="Search",
        width=15,
        command=search_student
    ).pack(pady=10)


def open_edit_student():
    edit_window = tk.Toplevel(root)
    edit_window.title("Edit Student")
    edit_window.geometry("400x430")
    edit_window.resizable(False, False)

    tk.Label(
        edit_window,
        text="EDIT STUDENT",
        font=("Arial", 16, "bold")
    ).pack(pady=15)

    tk.Label(edit_window, text="Enter Roll Number:").pack()

    roll_entry = tk.Entry(edit_window)
    roll_entry.pack(pady=8)

    fields = {}

    def find_student():
        roll_text = roll_entry.get().strip()

        if not roll_text.isdigit() or int(roll_text) <= 0:
            messagebox.showerror("Invalid Input", "Enter a valid roll number.")
            return

        roll_no = int(roll_text)
        student = database.search_student(roll_no)

        if student is None:
            messagebox.showerror("Not Found", "Student does not exist.")
            return

        roll_no, name, maths, science, english = student

        for widget in edit_window.winfo_children()[3:]:
            widget.destroy()

        tk.Label(edit_window, text="Student Name:").pack(pady=5)

        name_entry = tk.Entry(edit_window)
        name_entry.insert(0, name)
        name_entry.pack()

        fields["name"] = name_entry

        subject_values = {
            "Maths": maths,
            "Science": science,
            "English": english
        }

        for subject in ["Maths", "Science", "English"]:
            tk.Label(edit_window, text=subject + " Marks:").pack(pady=5)

            entry = tk.Entry(edit_window)
            entry.insert(0, str(subject_values[subject]))
            entry.pack()

            fields[subject] = entry

        def update_student():
            name = fields["name"].get().strip()

            if not name:
                messagebox.showerror("Invalid Input", "Name cannot be empty.")
                return

            marks = {}

            try:
                for subject in ["Maths", "Science", "English"]:
                    value = int(fields[subject].get())

                    if value < 0 or value > 100:
                        messagebox.showerror(
                            "Invalid Marks",
                            subject + " marks must be between 0 and 100."
                        )
                        return

                    marks[subject] = value

            except ValueError:
                messagebox.showerror("Invalid Input", "Marks must be numbers.")
                return

            database.update_student(
                roll_no,
                name,
                marks["Maths"],
                marks["Science"],
                marks["English"]
            )

            refresh_table()

            messagebox.showinfo("Success", "Student updated successfully!")
            edit_window.destroy()

        tk.Button(
            edit_window,
            text="Update Student",
            command=update_student
        ).pack(pady=15)

    tk.Button(
        edit_window,
        text="Find Student",
        command=find_student
    ).pack(pady=10)


def delete_student():
    selected = student_table.selection()

    if not selected:
        messagebox.showwarning(
            "Select Student",
            "Please select a student from the table."
        )
        return

    values = student_table.item(selected[0], "values")
    roll_no = int(values[1])

    confirm = messagebox.askyesno(
        "Confirm Delete",
        "Are you sure you want to delete this student?"
    )

    if confirm:
        database.delete_student(roll_no)
        refresh_table()

        messagebox.showinfo("Success", "Student deleted successfully!")


def exit_application():
    root.destroy()


database.initialize_database()
migrate_json_to_database()

root = tk.Tk()

root.title("Student Performance Manager")
root.geometry("1000x650")
root.resizable(False, False)

heading = tk.Label(
    root,
    text="STUDENT PERFORMANCE MANAGER",
    font=("Arial", 22, "bold")
)
heading.pack(pady=20)

button_frame = tk.Frame(root)
button_frame.pack(pady=10)

tk.Button(
    button_frame,
    text="Add Student",
    width=15,
    command=open_add_student
).grid(row=0, column=0, padx=8)

tk.Button(
    button_frame,
    text="View Students",
    width=15,
    command=open_view_students
).grid(row=0, column=1, padx=8)

tk.Button(
    button_frame,
    text="Search Student",
    width=15,
    command=open_search_student
).grid(row=0, column=2, padx=8)

tk.Button(
    button_frame,
    text="Edit Student",
    width=15,
    command=open_edit_student
).grid(row=0, column=3, padx=8)

tk.Button(
    button_frame,
    text="Delete Student",
    width=15,
    command=delete_student
).grid(row=0, column=4, padx=8)

tk.Button(
    button_frame,
    text="Exit",
    width=15,
    command=exit_application
).grid(row=0, column=5, padx=8)

table_frame = tk.Frame(root)
table_frame.pack(pady=25, padx=20, fill="both")

columns = (
    "Name",
    "Roll Number",
    "Maths",
    "Science",
    "English",
    "Average",
    "Grade"
)

student_table = ttk.Treeview(
    table_frame,
    columns=columns,
    show="headings",
    height=15
)

for column in columns:
    student_table.heading(column, text=column)
    student_table.column(column, width=125, anchor="center")

student_table.pack(fill="both", expand=True)

refresh_table()

root.mainloop()
