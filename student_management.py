students = []

def add_student():
    roll = input("Enter Roll Number: ")
    name = input("Enter Student Name: ")
    marks = input("Enter Marks: ")

    student = {
        "Roll": roll,
        "Name": name,
        "Marks": marks
    }

    students.append(student)
    print(" Student Added Successfully")

def view_students():
    if len(students) == 0:
        print("No Records Found")
        return

    print("\n----- Student Records -----")
    for student in students:
        print(f"Roll: {student['Roll']}")
        print(f"Name: {student['Name']}")
        print(f"Marks: {student['Marks']}")
        print("-" * 25)

def search_student():
    roll = input("Enter Roll Number to Search: ")

    for student in students:
        if student["Roll"] == roll:
            print("\nStudent Found")
            print(f"Name: {student['Name']}")
            print(f"Marks: {student['Marks']}")
            return

    print(" Student Not Found")

def delete_student():
    roll = input("Enter Roll Number to Delete: ")

    for student in students:
        if student["Roll"] == roll:
            students.remove(student)
            print(" Student Deleted Successfully")
            return

    print(" Student Not Found")

while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        delete_student()

    elif choice == "5":
        print("Thank You")
        break

    else:
        print("Invalid Choice")