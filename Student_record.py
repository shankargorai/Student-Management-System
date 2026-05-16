# List to store student records
students = []

# Add student
def add_student():
    id = int(input("Enter Roll: "))
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    marks = float(input("Enter Marks: "))

    student = {
        "Roll": id,
        "Name": name,
        "Age": age,
        "Marks": marks
    }

    students.append(student)
    print("Student Added Successfully!")


#display students
def display_students():
    if len(students) == 0:
        print("No Student Records Found.\n")
        return
    
    print("\nStudent Records: ")
    for student in students:
        print(student)
    print()


#search student
def search_students():
    roll = int(input("Enter roll: "))

    for student in students:
        if student["Roll"] == roll:
            print("Student Founc:")
            print(student)
            return
    
    print("Student not found!\n")


#update student
def update_students():
    roll = int(input("Enter roll number to update: "))
    
    for student in students:
        if student["Roll"] == roll:
            student["Name"] = input("Enter New Name: ")
            student["Age"] = int(input("Enter New Age: "))
            student["Marks"] = int(input("Enter New Marks: "))

            print("Student record updated successfully!\n")
            return
        
    print("Student not found.\n")


#Delete student
def delete_student():
    roll = int(input("Enter Roll Number to Delete: "))

    for student in students:
        if student["Roll"] == roll:
            students.remove(student)
            print("Student Deleted Successfully!\n")
            return
        
    print("Student not found.\n")


#Main Menu
while True:
    print("=======Student Record Management System======")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = int(input("Enter Your Choice: "))

    if choice == 1:
        add_student()
    
    elif choice == 2:
        display_students()
    
    elif choice == 3:
        search_students()

    elif choice == 4:
        update_students()
    
    elif choice == 5:
        delete_student()
    
    elif choice == 6:
        print("Exitting Program...")
        break
    
    else:
        print("Invalid Choice! Try Again.\n")