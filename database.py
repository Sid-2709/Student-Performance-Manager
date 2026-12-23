
import sqlite3

def initialize_database():
    connection = sqlite3.connect("students.db")
    cursor = connection.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students
    (
        roll_no INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        maths REAL,
        science REAL,
        english REAL
    )
    """)

    connection.commit()
    connection.close()


def add_student(roll_no, name, maths, science, english):
    connection = sqlite3.connect("students.db")
    cursor = connection.cursor()

    cursor.execute("""
    INSERT INTO students
    (roll_no, name, maths, science, english)
    VALUES (?, ?, ?, ?, ?)
    """, (roll_no, name, maths, science, english))

    connection.commit()
    connection.close()


def get_all_students():
    connection = sqlite3.connect("students.db")
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    connection.close()

    return students


def search_student(roll_no):
    connection = sqlite3.connect("students.db")
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM students WHERE roll_no = ?",
        (roll_no,)
    )

    student = cursor.fetchone()

    connection.close()

    return student


def update_student(roll_no, name, maths, science, english):
    connection = sqlite3.connect("students.db")
    cursor = connection.cursor()

    cursor.execute("""
    UPDATE students
    SET name = ?, maths = ?, science = ?, english = ?
    WHERE roll_no = ?
    """, (name, maths, science, english, roll_no))

    connection.commit()
    connection.close()


def delete_student(roll_no):
    connection = sqlite3.connect("students.db")
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM students WHERE roll_no = ?",
        (roll_no,)
    )

    connection.commit()
    connection.close()

initialize_database()

print(get_all_students())