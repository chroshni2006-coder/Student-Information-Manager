students = []

# Add Student
def add_student():
    name = input("Enter Name: ")
    roll = input("Enter Roll Number: ")
    branch = input("Enter Branch: ")
    marks = float(input("Enter Marks: "))

    student = {
        "name": name,
        "roll": roll,
        "branch": branch,
        "marks": marks
    }

    students.append(student)
    print("Student Added Successfully!\n")


# View Students
def view_students():

    if len(students) == 0:
        print("No Students Found!\n")
        return

    print("\n----- STUDENT LIST -----")

    for student in students:
        print(f"Name   : {student['name']}")
        print(f"Roll   : {student['roll']}")
        print(f"Branch : {student['branch']}")
        print(f"Marks  : {student['marks']}")
        print("------------------------")

    print()


# Search Student
def search_student():

    roll = input("Enter Roll Number to Search: ")

    for student in students:

        if student["roll"] == roll:
            print("\nStudent Found")
            print(student)
            return

    print("Student Not Found!\n")


# Update Student
def update_student():

    roll = input("Enter Roll Number to Update: ")

    for student in students:

        if student["roll"] == roll:

            student["name"] = input("Enter New Name: ")
            student["branch"] = input("Enter New Branch: ")
            student["marks"] = float(input("Enter New Marks: "))

            print("Student Updated Successfully!\n")
            return

    print("Student Not Found!\n")


# Delete Student
def delete_student():

    roll = input("Enter Roll Number to Delete: ")

    for student in students:

        if student["roll"] == roll:

            students.remove(student)

            print("Student Deleted Successfully!\n")
            return

    print("Student Not Found!\n")
    