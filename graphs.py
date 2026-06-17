import matplotlib.pyplot as plt
from student_operations import students

def show_marks_graph():

    if len(students) == 0:
        print("No Students Available!")
        return

    names = []
    marks = []

    for student in students:
        names.append(student["name"])
        marks.append(student["marks"])

    plt.bar(names, marks)

    plt.title("Student Marks")
    plt.xlabel("Students")
    plt.ylabel("Marks")

    plt.show()