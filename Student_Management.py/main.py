"""===== Student Management System =====
1.Add Student
2.View Student
3.Search Student
4.Delete Student
5.Exit
Enter Choice:"""

students = []
print("*"*40)
while True:
    print("===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    print("*"*40)
    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter Name: ")
        roll = input("Enter Roll Number: ")
        course = input("Enter Course: ")
        marks = input("Enter Marks: ")

        student = {
            "Name": name,
            "Roll": roll,
            "Course": course,
            "Marks": marks
        }

        students.append(student)

        print("Student Added Successfully!")

    elif choice == "2":

        if len(students) == 0:
            print("No Students Found")
        else:
            for s in students:
                print("------------------------")
                print("Name :", s["Name"])
                print("Roll :", s["Roll"])
                print("Course :", s["Course"])
                print("Marks :", s["Marks"])

    elif choice == "3":

        roll = input("Enter Roll Number: ")

        found = False

        for s in students:

            if s["Roll"] == roll:

                print("Student Found")
                print(s)

                found = True

        if not found:
            print("Student Not Found")

    elif choice == "4":

        roll = input("Enter Roll Number: ")

        for s in students:

            if s["Roll"] == roll:

                students.remove(s)

                print("Student Deleted")

                break

        else:
            print("Student Not Found")

    elif choice == "5":

        print("\n=======Thank You=======")
        print("\n\nProgram Execution Completed")

        break

    else:
        print("Invalid Choice")




