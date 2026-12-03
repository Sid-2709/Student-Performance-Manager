import json

def load_students():
    try:
        with open("students.json", "r") as file:
            data = json.load(file)

            if "students" in data:
                return data["students"]
            else:
                return []

    except FileNotFoundError:
        print("Student file not found.")
        return []

    except json.JSONDecodeError:
        print("Student file is empty or invalid.")
        return []

def save_students():
    data = {"students": students}
    with open("students.json", "w") as file:
        json.dump(data, file, indent=4)
    print("Records saved successfully!")

students = load_students()

def calculate_average(marks):
    if len(marks)==0:
        return 0
    total = sum(marks)
    average = total / len(marks)
    return average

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

def get_roll_no():
    while True:
        try:
            roll_no = int(input("Enter roll number: "))

            if roll_no > 0:
                return roll_no

            print("Roll number must be positive.")

        except ValueError:
            print("Enter a valid integer.")

def search_student(n):
    for student in students:
        if n == student["roll_no"]:
            average = calculate_average(student["marks"])
            grade = calculate_grade(average)
            
            print("-------------------------")
            print(f"Name: {student['name']}")
            print(f"Roll Number: {student['roll_no']}")
            print(f"Average: {average:.2f}")
            print(f"Grade: {grade}")
            return
    print("Student not found!")


def get_valid_name():
    while True:
        name = input("Enter the student's name: ").strip()

        if name == "":
            print("Name cannot be empty.")

        elif not name.replace(" ", "").isalpha():
            print("Enter only alphabetic characters.")

        else:
            return name


def get_valid_roll_no():
    while True:
        try:
            roll_no = int(input("Enter roll number: "))

            if roll_no <= 0:
                print("Roll number must be positive.")
                continue

            for student in students:
                if roll_no == student["roll_no"]:
                    print("Roll number already exists!")
                    break
            else:
                return roll_no

        except ValueError:
            print("Enter a valid integer.")

def get_valid_marks(subject):
    while True:
        try:
            marks = float(input("Enter " + subject + " marks: "))

            if 0 <= marks <= 100:
                return marks
            else:
                print("Marks must be between 0 and 100.")

        except ValueError:
            print("Please enter a valid number.")

def add_student():
    name = get_valid_name()
    roll_no = get_valid_roll_no()

    marks = []

    m1 = get_valid_marks("Maths")
    marks.append(m1)
    m2 = get_valid_marks("Science")
    marks.append(m2)
    m3 = get_valid_marks("English")
    marks.append(m3)

    new_student = {
        "name": name,
        "roll_no": roll_no,
        "marks": marks
    }

    students.append(new_student)
    save_students()
    print("Student added successfully!")

def display_students():
    if not students:
        print("No student records available!")
        return

    for student in students:
        average = calculate_average(student["marks"])
        grade = calculate_grade(average)

        print("-------------------------")
        print(f"Name: {student['name']}")
        print(f"Roll Number: {student['roll_no']}")
        print(f"Average: {average:.2f}")
        print(f"Grade: {grade}")

def edit_student():
    roll_no = get_roll_no()

    for student in students:
        if student["roll_no"] == roll_no:
            print("Student found!")
            print(student)

            print("1. Edit name")
            print("2. Edit Maths marks")
            print("3. Edit Science marks")
            print("4. Edit English marks")

            choice = input("Enter your choice: ")

            if choice == "1":
                student["name"] = get_valid_name()

            elif choice == "2":
                student["marks"][0] = get_valid_marks("Maths")

            elif choice == "3":
                student["marks"][1] = get_valid_marks("Science")

            elif choice == "4":
                student["marks"][2] = get_valid_marks("English")

            else:
                print("Invalid choice!")
                return

            save_students()
            print("Student record updated successfully!")
            return

    print("Student not found!")

def delete_student(roll_no):
    for student in students:
        if roll_no==student["roll_no"]:
            print(student)
            choice=input("Are you sure you want to delete(1:yes and 2:no): ")
            if choice=='1' :
                students.remove(student)
                save_students()
                print("Student deleted successfully!")
            else:
                print("Deletion cancelled!")
            return
    print("Student not found!")

while True:
    print("\n===== STUDENT PERFORMANCE MANAGER =====")
    print("1. Add New Student")
    print("2. Search Student")
    print("3. Display All Students")
    print("4. Edit student details")
    print("5. Delete student details")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        n = get_roll_no()
        search_student(n)

    elif choice == "3":
        display_students()

    elif choice == "4":
        edit_student()

    elif choice == "5":
        n = get_roll_no()
        delete_student(n)

    elif choice == "6":
        print("Thank you for using Student Performance Manager!")
        break

    else:
        print("Invalid choice!")