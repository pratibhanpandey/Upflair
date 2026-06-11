#student management system
students = {}

while True:
    print("\n1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        roll = input("Enter Roll No: ")
        name = input("Enter Name: ")
        marks = int(input("Enter Marks: "))

        students[roll] = (name, marks)

    elif choice == 2:
        for roll, data in students.items():
            print("Roll:", roll,
                  "Name:", data[0],
                  "Marks:", data[1])

    elif choice == 3:
        roll = input("Enter Roll No: ")

        if roll in students:
            print(students[roll])
        else:
            print("Student Not Found")

    elif choice == 4:
        break

    else:
        print("Invalid Choice")