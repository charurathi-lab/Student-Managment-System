from database import *
create_table()
while True:
    print("1.Add Student")
    print("2.View Students")
    print("3.Search Student")
    print("4. Update Student Marks")
    print("5. Delete Student")
    print("6.Exit")
    choice = input("Enter your choice:")
    if choice == "1":
        name = input("Enter student name:")
        age = int(input("Enter student age:"))
        course = input("Enter student course:")
        marks = float(input("Enter student marks:"))

        add_student(name, age, course, marks)

    elif choice == "2":
        view_students()

    elif choice == "3":
        student_id = int(input("Enter student ID:"))
        search_student(student_id)

    elif choice == "4":
        student_id = int(input("Enter student ID:"))
        marks = float(input("Enter new marks:"))
        update_student(student_id, marks)

    elif choice == "5":
        student_id = int(input("Enter student ID:"))
        delete_student(student_id)

    elif choice == "6":
        print("Thank you for using the system!")

    else:
        print("Invalid choice. Please try again.")

