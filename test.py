# List to store student records
students = []

# Function to add student
def add_student():
    roll = int(input("Enter Roll Number: "))
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    marks = float(input("Enter Marks: "))

    student = {
        "Roll": roll,
        "Name": name,
        "Age": age,
        "Marks": marks
    }

    students.append(student)
    print("Student added successfully!\n")


# Function to display all students
def display_students():
    if len(students) == 0:
        print("No student records found.\n")
        return

    print("\nStudent Records:")
    for student in students:
        print(student)
    print()


# Function to search student
def search_student():
    roll = int(input("Enter Roll Number to search: "))

    for student in students:
        if student["Roll"] == roll:
            print("Student Found:")
            print(student)
            return

    print("Student not found.\n")


# Function to update student
def update_student():
    roll = int(input("Enter Roll Number to update: "))

    for student in students:
        if student["Roll"] == roll:
            student["Name"] = input("Enter New Name: ")
            student["Age"] = int(input("Enter New Age: "))
            student["Marks"] = float(input("Enter New Marks: "))

            print("Student record updated successfully!\n")
            return

    print("Student not found.\n")


# Function to delete student
def delete_student():
    roll = int(input("Enter Roll Number to delete: "))

    for student in students:
        if student["Roll"] == roll:
            students.remove(student)
            print("Student deleted successfully!\n")
            return

    print("Student not found.\n")


# Main Menu
while True:
    print("===== Student Record Management System =====")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        add_student()

    elif choice == 2:
        display_students()

    elif choice == 3:
        search_student()

    elif choice == 4:
        update_student()

    elif choice == 5:
        delete_student()

    elif choice == 6:
        print("Exiting Program...")
        break

    else:
        print("Invalid choice! Try again.\n")