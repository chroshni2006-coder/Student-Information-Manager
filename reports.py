#this calculates
#Calculates grades
#find topper
#count total students
#count students in each branch


from student_operations import students

# Calculate Grade
def calculate_grade():

    roll = input("Enter Roll Number: ")

    for student in students:

        if student["roll"] == roll:

            marks = student["marks"]

            if marks >= 90:
                grade = "A"
            elif marks >= 80:
                grade = "B"
            elif marks >= 70:
                grade = "C"
            elif marks >= 60:
                grade = "D"
            else:
                grade = "F"

            print(f"Grade = {grade}\n")
            return

    print("Student Not Found!\n")


# Find Topper
def find_topper():

    if len(students) == 0:
        print("No Students Available!\n")
        return

    topper = max(students, key=lambda x: x["marks"])

    print("\n----- TOPPER -----")
    print(f"Name  : {topper['name']}")
    print(f"Roll  : {topper['roll']}")
    print(f"Marks : {topper['marks']}\n")


# Total Students
def total_students():

    print(f"Total Students = {len(students)}\n")


# Branch Wise Count
def branch_wise_count():

    if len(students) == 0:
        print("No Students Available!\n")
        return

    branches = {}

    for student in students:

        branch = student["branch"]

        if branch in branches:
            branches[branch] += 1
        else:
            branches[branch] = 1

    print("\n----- BRANCH WISE COUNT -----")

    for branch, count in branches.items():
        print(f"{branch} : {count}")

    print()
    