
import csv
import statistics
from pathlib import Path

CSV_FILE = Path(__file__).with_name("students_data.csv")

subjects = [
    "Maths_marks",
    "Science_marks",
    "DSA_marks",
    "Python_marks",
    "UHV_marks"
]

fieldnames = ["roll_no", "name", "age"] + subjects


def load_data():
    data = {}

    if not CSV_FILE.exists():
        return data

    with open(CSV_FILE, "r", newline="") as f:
        reader = csv.DictReader(f)

        for row in reader:
            roll = row.get("roll_no") or row.get("Roll_No")
            if not roll:
                continue

            try:
                student = {
                    "roll_no": str(roll),
                    "name": row.get("name") or row.get("Name") or "",
                    "age": int(row.get("age") or row.get("Age") or 0)
                }

                for subject in subjects:
                    student[subject] = float(row.get(subject) or 0)

                data[str(roll)] = student

            except ValueError:
                print("Skipping invalid student record.")

    return data


students_data = load_data()


def save_data():
    with open(CSV_FILE, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(students_data.values())

    print("Data saved successfully!")


def get_marks(subject):
    while True:
        try:
            marks = float(input(f"Enter {subject} marks: "))
            if 0 <= marks <= 100:
                return marks
            print("Marks must be between 0 and 100.")
        except ValueError:
            print("Please enter a valid number.")


def add_student():
    roll_no = input("Enter Roll No: ").strip()

    if not roll_no:
        print("Roll No cannot be empty.")
        return

    if roll_no in students_data:
        print("Student already exists!")
        return

    name = input("Enter Name: ")

    try:
        age = int(input("Enter Age: "))
    except ValueError:
        print("Invalid age.")
        return

    student = {
        "roll_no": roll_no,
        "name": name,
        "age": age
    }

    for subject in subjects:
        student[subject] = get_marks(subject)

    students_data[roll_no] = student
    save_data()
    print("Student added successfully!")


def view_all_students():
    if not students_data:
        print("No student records found.")
        return

    for roll, student in students_data.items():
        print(f"\nRoll No: {roll}")
        for key, value in student.items():
            print(f"{key}: {value}")


def search_student():
    roll_no = input("Enter Roll No to search: ").strip()

    if roll_no in students_data:
        print(students_data[roll_no])
    else:
        print("Student not found.")


def update_marks():
    roll_no = input("Enter Roll No: ").strip()

    if roll_no not in students_data:
        print("Student not found.")
        return

    for i, subject in enumerate(subjects, start=1):
        print(f"{i}. Update {subject}")

    print("6. Update All Marks")
    print("7. Exit")

    choice = input("Enter choice (1-7): ")

    if choice == "7":
        return

    elif choice == "6":
        for subject in subjects:
            students_data[roll_no][subject] = get_marks(subject)

    elif choice in ["1", "2", "3", "4", "5"]:
        subject = subjects[int(choice) - 1]
        students_data[roll_no][subject] = get_marks(subject)

    else:
        print("Invalid choice.")
        return

    save_data()
    print("Marks updated successfully!")


def delete_student():
    roll_no = input("Enter Roll No to delete: ").strip()

    if roll_no in students_data:
        del students_data[roll_no]
        save_data()
        print("Student deleted successfully!")
    else:
        print("Student not found.")


def calculate_percentage_and_grade(roll_no):
    if roll_no not in students_data:
        print("Student not found.")
        return

    student = students_data[roll_no]

    total = sum(student[subject] for subject in subjects)
    percentage = (total / 500) * 100

    if percentage >= 90:
        grade = "A"
    elif percentage >= 80:
        grade = "B"
    elif percentage >= 70:
        grade = "C"
    elif percentage >= 60:
        grade = "D"
    else:
        grade = "F"

    print(f"Total Marks: {total}/500")
    print(f"Percentage: {percentage:.2f}%")
    print(f"Grade: {grade}")


def show_topper():
    if not students_data:
        print("No students available.")
        return

    topper = max(
        students_data.values(),
        key=lambda student: sum(
            student[subject] for subject in subjects
        )
    )

    total = sum(topper[subject] for subject in subjects)

    print(f"Topper: {topper['name']}")
    print(f"Roll No: {topper['roll_no']}")
    print(f"Total Marks: {total}/500")


def class_statistics():
    if not students_data:
        print("No records available.")
        return

    totals = [
        sum(student[subject] for subject in subjects)
        for student in students_data.values()
    ]

    print(f"Mean: {statistics.mean(totals):.2f}")
    print(f"Median: {statistics.median(totals):.2f}")

    modes = statistics.multimode(totals)

    if len(modes) == 1:
        print(f"Mode: {modes[0]:.2f}")
    else:
        print("No unique mode.")


while True:
    print("\n========== STUDENT RECORDS ==========")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student by Roll No")
    print("4. Update Student Marks")
    print("5. Delete Student")
    print("6. Calculate Percentage & Grade")
    print("7. Show Class Topper")
    print("8. Show Class Statistics")
    print("9. Save Data")
    print("10. Exit")

    choice = input("Enter your choice (1-10): ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_all_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_marks()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        roll_no = input("Enter Roll No: ").strip()
        calculate_percentage_and_grade(roll_no)

    elif choice == "7":
        show_topper()

    elif choice == "8":
        class_statistics()

    elif choice == "9":
        save_data()

    elif choice == "10":
        print("Exiting...")
        break

    else:
        print("Invalid choice. Try again.")

print("CSV file location:", CSV_FILE)

import csv
import statistics
from pathlib import Path

CSV_FILE = Path(__file__).with_name("students_data.csv")

subjects = [
    "Maths_marks",
    "Science_marks",
    "DSA_marks",
    "Python_marks",
    "UHV_marks"
]

fieldnames = ["roll_no", "name", "age"] + subjects


def load_data():
    data = {}

    if not CSV_FILE.exists():
        return data

    with open(CSV_FILE, "r", newline="") as f:
        reader = csv.DictReader(f)

        for row in reader:
            roll = row.get("roll_no") or row.get("Roll_No")
            if not roll:
                continue

            try:
                student = {
                    "roll_no": str(roll),
                    "name": row.get("name") or row.get("Name") or "",
                    "age": int(row.get("age") or row.get("Age") or 0)
                }

                for subject in subjects:
                    student[subject] = float(row.get(subject) or 0)

                data[str(roll)] = student

            except ValueError:
                print("Skipping invalid student record.")

    return data


students_data = load_data()


def save_data():
    with open(CSV_FILE, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(students_data.values())

    print("Data saved successfully!")


def get_marks(subject):
    while True:
        try:
            marks = float(input(f"Enter {subject} marks: "))
            if 0 <= marks <= 100:
                return marks
            print("Marks must be between 0 and 100.")
        except ValueError:
            print("Please enter a valid number.")


def add_student():
    roll_no = input("Enter Roll No: ").strip()

    if not roll_no:
        print("Roll No cannot be empty.")
        return

    if roll_no in students_data:
        print("Student already exists!")
        return

    name = input("Enter Name: ")

    try:
        age = int(input("Enter Age: "))
    except ValueError:
        print("Invalid age.")
        return

    student = {
        "roll_no": roll_no,
        "name": name,
        "age": age
    }

    for subject in subjects:
        student[subject] = get_marks(subject)

    students_data[roll_no] = student
    save_data()
    print("Student added successfully!")


def view_all_students():
    if not students_data:
        print("No student records found.")
        return

    for roll, student in students_data.items():
        print(f"\nRoll No: {roll}")
        for key, value in student.items():
            print(f"{key}: {value}")


def search_student():
    roll_no = input("Enter Roll No to search: ").strip()

    if roll_no in students_data:
        print(students_data[roll_no])
    else:
        print("Student not found.")


def update_marks():
    roll_no = input("Enter Roll No: ").strip()

    if roll_no not in students_data:
        print("Student not found.")
        return

    for i, subject in enumerate(subjects, start=1):
        print(f"{i}. Update {subject}")

    print("6. Update All Marks")
    print("7. Exit")

    choice = input("Enter choice (1-7): ")

    if choice == "7":
        return

    elif choice == "6":
        for subject in subjects:
            students_data[roll_no][subject] = get_marks(subject)

    elif choice in ["1", "2", "3", "4", "5"]:
        subject = subjects[int(choice) - 1]
        students_data[roll_no][subject] = get_marks(subject)

    else:
        print("Invalid choice.")
        return

    save_data()
    print("Marks updated successfully!")


def delete_student():
    roll_no = input("Enter Roll No to delete: ").strip()

    if roll_no in students_data:
        del students_data[roll_no]
        save_data()
        print("Student deleted successfully!")
    else:
        print("Student not found.")


def calculate_percentage_and_grade(roll_no):
    if roll_no not in students_data:
        print("Student not found.")
        return

    student = students_data[roll_no]

    total = sum(student[subject] for subject in subjects)
    percentage = (total / 500) * 100

    if percentage >= 90:
        grade = "A"
    elif percentage >= 80:
        grade = "B"
    elif percentage >= 70:
        grade = "C"
    elif percentage >= 60:
        grade = "D"
    else:
        grade = "F"

    print(f"Total Marks: {total}/500")
    print(f"Percentage: {percentage:.2f}%")
    print(f"Grade: {grade}")


def show_topper():
    if not students_data:
        print("No students available.")
        return

    topper = max(
        students_data.values(),
        key=lambda student: sum(
            student[subject] for subject in subjects
        )
    )

    total = sum(topper[subject] for subject in subjects)

    print(f"Topper: {topper['name']}")
    print(f"Roll No: {topper['roll_no']}")
    print(f"Total Marks: {total}/500")


def class_statistics():
    if not students_data:
        print("No records available.")
        return

    totals = [
        sum(student[subject] for subject in subjects)
        for student in students_data.values()
    ]

    print(f"Mean: {statistics.mean(totals):.2f}")
    print(f"Median: {statistics.median(totals):.2f}")

    modes = statistics.multimode(totals)

    if len(modes) == 1:
        print(f"Mode: {modes[0]:.2f}")
    else:
        print("No unique mode.")


while True:
    print("\n========== STUDENT RECORDS ==========")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student by Roll No")
    print("4. Update Student Marks")
    print("5. Delete Student")
    print("6. Calculate Percentage & Grade")
    print("7. Show Class Topper")
    print("8. Show Class Statistics")
    print("9. Save Data")
    print("10. Exit")

    choice = input("Enter your choice (1-10): ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_all_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_marks()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        roll_no = input("Enter Roll No: ").strip()
        calculate_percentage_and_grade(roll_no)

    elif choice == "7":
        show_topper()

    elif choice == "8":
        class_statistics()

    elif choice == "9":
        save_data()

    elif choice == "10":
        print("Exiting...")
        break

    else:
        print("Invalid choice. Try again.")

print("CSV file location:", CSV_FILE)
