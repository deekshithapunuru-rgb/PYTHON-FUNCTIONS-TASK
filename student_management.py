import csv
import os

FILE_NAME = "students.csv"

# Create CSV file if it does not exist
if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["ID", "Name", "Age", "Course"])


# Add Student
def add_student():
    sid = input("Enter Student ID: ")
    name = input("Enter Student Name: ")
    age = input("Enter Student Age: ")
    course = input("Enter Student Course: ")

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([sid, name, age, course])

    print("Student added successfully!")


# View Students
def view_students():
    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        for row in reader:
            print(row)


# Search Student
def search_student():
    sid = input("Enter Student ID to search: ")

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        next(reader)

        for row in reader:
            if row[0] == sid:
                print("Student Found:", row)
                return

    print("Student not found!")


# Delete Student
def delete_student():
    sid = input("Enter Student ID to delete: ")

    with open(FILE_NAME, "r") as file:
        rows = list(csv.reader(file))

    updated = [rows[0]] + [row for row in rows[1:] if row[0] != sid]

    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(updated)

    print("Delete operation completed!")


# Main Menu
while True:
    print("\nSTUDENT RECORD MANAGEMENT SYSTEM")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    try:
        choice = int(input("Enter your choice: "))

        if choice == 1:
            add_student()
        elif choice == 2:
            view_students()
        elif choice == 3:
            search_student()
        elif choice == 4:
            delete_student()
        elif choice == 5:
            print("Thank you!")
            break
        else:
            print("Invalid choice!")

    except ValueError:
        print("Please enter a valid number!")
