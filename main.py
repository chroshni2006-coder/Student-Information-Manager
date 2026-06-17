from graphs import show_marks_graph
from student_operations import (
    add_student,
    view_students,
    search_student,
    update_student,
    delete_student
)

from reports import (
    calculate_grade,
    find_topper,
    total_students,
    branch_wise_count
)



while True:

    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Calculate Grade")
    print("7. Find Topper")
    print("8. Total Students")
    print("9. Branch Wise Count")
    print("10. Show marks Graph")
    print("11. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_student()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        calculate_grade()

    elif choice == "7":
        find_topper()

    elif choice == "8":
        total_students()

    elif choice == "9":
        branch_wise_count()

    elif choice == "10":
        show_marks_graph()
    elif choice == "11":
        print("Thank you!")
        break

    else:
        print("Invalid Choice!")
